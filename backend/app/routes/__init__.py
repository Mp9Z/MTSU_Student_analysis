from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app import db
from app.models import Student, Course, Enrollment, Grade, Attendance, RiskAssessment, Assignment, Submission
from app.utils.risk_detection import assess_student_risk
from sqlalchemy import func
import pandas as pd

api_bp = Blueprint('api', __name__)

# ==================== STUDENTS ====================
@api_bp.route('/students', methods=['GET'])
def get_students():
    """Get all students with optional filtering"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    risk_filter = request.args.get('risk_level')
    
    query = Student.query
    if risk_filter:
        query = query.filter_by(risk_level=risk_filter)
    
    paginated = query.paginate(page=page, per_page=per_page)
    
    return jsonify({
        'data': [{
            'id': s.id,
            'student_id': s.student_id,
            'name': f"{s.first_name} {s.last_name}",
            'email': s.email,
            'major': s.major,
            'gpa': s.gpa,
            'risk_level': s.risk_level,
            'is_active': s.is_active
        } for s in paginated.items],
        'total': paginated.total,
        'pages': paginated.pages
    }), 200

@api_bp.route('/students/<student_id>', methods=['GET'])
def get_student(student_id):
    """Get student details"""
    student = Student.query.filter_by(id=student_id).first()
    if not student:
        return jsonify({'error': 'Student not found'}), 404
    
    enrollments = Enrollment.query.filter_by(student_id=student_id, status='active').all()
    
    return jsonify({
        'id': student.id,
        'student_id': student.student_id,
        'first_name': student.first_name,
        'last_name': student.last_name,
        'email': student.email,
        'major': student.major,
        'gpa': student.gpa,
        'risk_level': student.risk_level,
        'enrollment_count': len(enrollments),
        'enrollments': [e.course_id for e in enrollments]
    }), 200

@api_bp.route('/students', methods=['POST'])
def create_student():
    """Create a new student"""
    data = request.get_json()
    
    if not data.get('student_id') or not data.get('email'):
        return jsonify({'error': 'Missing required fields'}), 400
    
    student = Student(
        student_id=data['student_id'],
        first_name=data.get('first_name', ''),
        last_name=data.get('last_name', ''),
        email=data['email'],
        major=data.get('major')
    )
    
    db.session.add(student)
    db.session.commit()
    
    return jsonify({'id': student.id, 'message': 'Student created'}), 201

# ==================== COURSES ====================
@api_bp.route('/courses', methods=['GET'])
def get_courses():
    """Get all courses"""
    courses = Course.query.all()
    
    return jsonify({
        'data': [{
            'id': c.id,
            'course_code': c.course_code,
            'course_name': c.course_name,
            'instructor': c.instructor,
            'section': c.section,
            'semester': c.semester,
            'enrolled': len(c.enrollments)
        } for c in courses]
    }), 200

@api_bp.route('/courses', methods=['POST'])
def create_course():
    """Create a new course"""
    data = request.get_json()
    
    if not data.get('course_code') or not data.get('course_name'):
        return jsonify({'error': 'Missing required fields'}), 400
    
    course = Course(
        course_code=data['course_code'],
        course_name=data['course_name'],
        instructor=data.get('instructor', ''),
        section=data.get('section', ''),
        semester=data.get('semester', ''),
        credits=data.get('credits', 3)
    )
    
    db.session.add(course)
    db.session.commit()
    
    return jsonify({'id': course.id, 'message': 'Course created'}), 201

# ==================== DASHBOARD/KPI ====================
@api_bp.route('/dashboard/kpis', methods=['GET'])
def get_kpis():
    """Get key performance indicators"""
    total_students = db.session.query(func.count(Student.id)).scalar()
    active_students = db.session.query(func.count(Student.id)).filter(Student.is_active == True).scalar()
    at_risk_high = db.session.query(func.count(Student.id)).filter(Student.risk_level == 'high').scalar()
    at_risk_medium = db.session.query(func.count(Student.id)).filter(Student.risk_level == 'medium').scalar()
    avg_gpa = db.session.query(func.avg(Student.gpa)).scalar() or 0.0
    
    return jsonify({
        'total_students': total_students,
        'active_students': active_students,
        'at_risk_high': at_risk_high,
        'at_risk_medium': at_risk_medium,
        'average_gpa': round(avg_gpa, 2),
        'timestamp': pd.Timestamp.now().isoformat()
    }), 200

@api_bp.route('/dashboard/at-risk-students', methods=['GET'])
def get_at_risk_students():
    """Get at-risk students with details"""
    risk_level = request.args.get('level', 'high')
    
    at_risk = Student.query.filter_by(risk_level=risk_level).all()
    
    result = []
    for student in at_risk:
        risk_assessment = RiskAssessment.query.filter_by(student_id=student.id).first()
        result.append({
            'id': student.id,
            'student_id': student.student_id,
            'name': f"{student.first_name} {student.last_name}",
            'gpa': student.gpa,
            'risk_level': student.risk_level,
            'risk_factors': risk_assessment.risk_factors if risk_assessment else [],
            'flagged_date': risk_assessment.flagged_date.isoformat() if risk_assessment else None
        })
    
    return jsonify({'data': result}), 200

@api_bp.route('/dashboard/attendance-summary', methods=['GET'])
def get_attendance_summary():
    """Get attendance statistics"""
    course_id = request.args.get('course_id')
    
    query = Attendance.query
    if course_id:
        query = query.filter_by(course_id=course_id)
    
    total_records = query.count()
    present = query.filter_by(status='present').count()
    absent = query.filter_by(status='absent').count()
    tardy = query.filter_by(status='tardy').count()
    
    return jsonify({
        'total': total_records,
        'present': present,
        'absent': absent,
        'tardy': tardy,
        'attendance_rate': round(present / total_records * 100, 2) if total_records > 0 else 0
    }), 200

# ==================== RISK ASSESSMENT ====================
@api_bp.route('/risk-assessment/calculate', methods=['POST'])
def calculate_risk():
    """Calculate and update risk assessment for a student"""
    data = request.get_json()
    student_id = data.get('student_id')
    course_id = data.get('course_id')
    
    if not student_id or not course_id:
        return jsonify({'error': 'Missing student_id or course_id'}), 400
    
    result = assess_student_risk(student_id, course_id)
    
    # Update or create risk assessment
    risk_assessment = RiskAssessment.query.filter_by(
        student_id=student_id,
        course_id=course_id
    ).first()
    
    if not risk_assessment:
        risk_assessment = RiskAssessment(student_id=student_id, course_id=course_id)
    
    risk_assessment.risk_level = result['risk_level']
    risk_assessment.risk_factors = result['risk_factors']
    risk_assessment.gpa_below_threshold = result['gpa_below_threshold']
    risk_assessment.low_attendance = result['low_attendance']
    risk_assessment.missing_assignments = result['missing_assignments']
    risk_assessment.failing_tests = result['failing_tests']
    
    db.session.add(risk_assessment)
    
    # Update student risk level
    student = Student.query.get(student_id)
    if student:
        student.risk_level = result['risk_level']
    
    db.session.commit()
    
    return jsonify(result), 200

# ==================== ANALYTICS & PERFORMANCE ====================
@api_bp.route('/analytics/performance-distribution', methods=['GET'])
def get_performance_distribution():
    """Get distribution of students by performance level"""
    excellent = db.session.query(func.count(Student.id)).filter(Student.performance_level == 'excellent').scalar() or 0
    good = db.session.query(func.count(Student.id)).filter(Student.performance_level == 'good').scalar() or 0
    average = db.session.query(func.count(Student.id)).filter(Student.performance_level == 'average').scalar() or 0
    poor = db.session.query(func.count(Student.id)).filter(Student.performance_level == 'poor').scalar() or 0
    
    return jsonify({
        'excellent': excellent,
        'good': good,
        'average': average,
        'poor': poor,
        'total': excellent + good + average + poor
    }), 200

@api_bp.route('/analytics/risk-distribution', methods=['GET'])
def get_risk_distribution():
    """Get distribution of students by risk level"""
    high = db.session.query(func.count(Student.id)).filter(Student.risk_level == 'high').scalar() or 0
    medium = db.session.query(func.count(Student.id)).filter(Student.risk_level == 'medium').scalar() or 0
    low = db.session.query(func.count(Student.id)).filter(Student.risk_level == 'low').scalar() or 0
    none = db.session.query(func.count(Student.id)).filter(Student.risk_level == 'none').scalar() or 0
    
    return jsonify({
        'high': high,
        'medium': medium,
        'low': low,
        'none': none,
        'total': high + medium + low + none
    }), 200

@api_bp.route('/analytics/performance-metrics', methods=['GET'])
def get_performance_metrics():
    """Get overall performance metrics"""
    total_students = db.session.query(func.count(Student.id)).scalar() or 0
    avg_percentage = db.session.query(func.avg(Student.percentage)).scalar() or 0
    avg_gpa = db.session.query(func.avg(Student.grade_point)).scalar() or 0
    avg_final = db.session.query(func.avg(Student.final_exam_marks)).scalar() or 0
    avg_sessional = db.session.query(func.avg(Student.sessional_total)).scalar() or 0
    
    # Grade distribution
    grade_a = db.session.query(func.count(Student.id)).filter(Student.letter_grade == 'A').scalar() or 0
    grade_b_plus = db.session.query(func.count(Student.id)).filter(Student.letter_grade == 'B+').scalar() or 0
    grade_b = db.session.query(func.count(Student.id)).filter(Student.letter_grade == 'B').scalar() or 0
    grade_c = db.session.query(func.count(Student.id)).filter(Student.letter_grade == 'C').scalar() or 0
    grade_f = db.session.query(func.count(Student.id)).filter(Student.letter_grade == 'F').scalar() or 0
    
    return jsonify({
        'total_students': total_students,
        'average_percentage': round(avg_percentage, 2),
        'average_gpa': round(avg_gpa, 2),
        'average_final_marks': round(avg_final, 2),
        'average_sessional_marks': round(avg_sessional, 2),
        'grade_distribution': {
            'A': grade_a,
            'B+': grade_b_plus,
            'B': grade_b,
            'C': grade_c,
            'F': grade_f
        }
    }), 200

@api_bp.route('/analytics/students-by-performance', methods=['GET'])
def get_students_by_performance():
    """Get students filtered by performance level"""
    performance_level = request.args.get('level', 'average')  # excellent, good, average, poor
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    
    query = Student.query.filter_by(performance_level=performance_level).order_by(Student.percentage.desc())
    paginated = query.paginate(page=page, per_page=per_page)
    
    students = []
    for s in paginated.items:
        students.append({
            'id': s.id,
            'roll_no': s.roll_no,
            'student_id': s.student_id,
            'name': f"{s.first_name} {s.last_name}",
            'percentage': s.percentage,
            'letter_grade': s.letter_grade,
            'gpa': s.grade_point,
            'sessional_total': s.sessional_total,
            'final_exam': s.final_exam_marks,
            'performance_level': s.performance_level,
            'risk_level': s.risk_level
        })
    
    return jsonify({
        'data': students,
        'total': paginated.total,
        'pages': paginated.pages,
        'current_page': page
    }), 200

@api_bp.route('/analytics/at-risk-students-enhanced', methods=['GET'])
def get_at_risk_students_enhanced():
    """Get at-risk students with enhanced details"""
    risk_level = request.args.get('level', 'high')  # high, medium, low
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    
    query = Student.query.filter_by(risk_level=risk_level).order_by(Student.percentage.asc())
    paginated = query.paginate(page=page, per_page=per_page)
    
    students = []
    for s in paginated.items:
        risk_factors = []
        
        if s.percentage and s.percentage < 50:
            risk_factors.append("Low overall performance")
        if s.grade_point and s.grade_point < 2.0:
            risk_factors.append("Low GPA")
        if s.final_exam_marks and s.final_exam_marks < 30:
            risk_factors.append("Poor final exam performance")
        if s.sessional_total and s.sessional_total < 30:
            risk_factors.append("Low sessional marks")
        if s.assignment_marks and s.assignment_marks < 7:
            risk_factors.append("Low assignment performance")
        
        students.append({
            'id': s.id,
            'roll_no': s.roll_no,
            'student_id': s.student_id,
            'name': f"{s.first_name} {s.last_name}",
            'percentage': s.percentage,
            'letter_grade': s.letter_grade,
            'gpa': s.grade_point,
            'sessional_total': s.sessional_total,
            'final_exam': s.final_exam_marks,
            'quiz_marks': s.quiz_marks,
            'assignment_marks': s.assignment_marks,
            'mid_term_marks': s.mid_term_marks,
            'performance_level': s.performance_level,
            'risk_level': s.risk_level,
            'risk_factors': risk_factors
        })
    
    return jsonify({
        'data': students,
        'total': paginated.total,
        'pages': paginated.pages,
        'current_page': page
    }), 200

@api_bp.route('/analytics/top-performers', methods=['GET'])
def get_top_performers():
    """Get top performing students"""
    limit = request.args.get('limit', 10, type=int)
    
    top_students = Student.query.order_by(Student.percentage.desc()).limit(limit).all()
    
    students = []
    for s in top_students:
        students.append({
            'id': s.id,
            'roll_no': s.roll_no,
            'student_id': s.student_id,
            'name': f"{s.first_name} {s.last_name}",
            'percentage': s.percentage,
            'letter_grade': s.letter_grade,
            'gpa': s.grade_point,
            'performance_level': s.performance_level
        })
    
    return jsonify({'data': students}), 200

@api_bp.route('/analytics/marks-breakdown', methods=['GET'])
def get_marks_breakdown():
    """Get breakdown of average marks by component"""
    avg_quiz = db.session.query(func.avg(Student.quiz_marks)).scalar() or 0
    avg_assignment = db.session.query(func.avg(Student.assignment_marks)).scalar() or 0
    avg_mid_term = db.session.query(func.avg(Student.mid_term_marks)).scalar() or 0
    avg_final = db.session.query(func.avg(Student.final_exam_marks)).scalar() or 0
    
    return jsonify({
        'quiz': {'average': round(avg_quiz, 2), 'max': 15},
        'assignment': {'average': round(avg_assignment, 2), 'max': 15},
        'mid_term': {'average': round(avg_mid_term, 2), 'max': 45},
        'final_exam': {'average': round(avg_final, 2), 'max': 75}
    }), 200

@api_bp.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy'}), 200
