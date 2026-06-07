from app.models import Student, Grade, Attendance, Submission, Assignment, Course, RiskAssessment
from sqlalchemy import func
from datetime import datetime, timedelta

def assess_student_risk(student_id, course_id):
    """
    Assess risk level for a student in a specific course.
    Returns risk assessment with risk factors and level.
    """
    student = Student.query.get(student_id)
    course = Course.query.get(course_id)
    
    if not student or not course:
        return {'error': 'Student or course not found'}
    
    risk_factors = []
    risk_level = 'none'
    gpa_below_threshold = False
    low_attendance = False
    missing_assignments = 0
    failing_tests = False
    
    # 1. Check GPA threshold (< 2.0)
    gpa_threshold = 2.0
    if student.gpa < gpa_threshold:
        risk_factors.append(f'GPA below {gpa_threshold}: {student.gpa}')
        gpa_below_threshold = True
    
    # 2. Check attendance (< 80%)
    attendance_records = Attendance.query.filter_by(
        student_id=student_id,
        course_id=course_id
    ).all()
    
    if attendance_records:
        present_count = sum(1 for a in attendance_records if a.status == 'present')
        attendance_rate = (present_count / len(attendance_records)) * 100
        if attendance_rate < 80:
            risk_factors.append(f'Low attendance rate: {attendance_rate:.1f}%')
            low_attendance = True
    
    # 3. Check missing assignments (> 3)
    submissions = Submission.query.join(Assignment).filter(
        Submission.student_id == student_id,
        Assignment.course_id == course_id
    ).all()
    
    total_assignments = Assignment.query.filter_by(course_id=course_id).count()
    submitted = sum(1 for s in submissions if s.status in ['submitted', 'graded'])
    missing = total_assignments - submitted
    missing_assignments = missing
    
    if missing > 3:
        risk_factors.append(f'Missing {missing} assignments')
    
    # 4. Check recent failing grades (< 60%)
    grades = Grade.query.filter_by(student_id=student_id, course_id=course_id).all()
    if grades:
        recent_grades = grades[-5:] if len(grades) > 5 else grades
        failing_grades = [g for g in recent_grades if g.numeric_grade and g.numeric_grade < 60]
        if failing_grades:
            risk_factors.append(f'Failing grades detected: {len(failing_grades)} recent')
            failing_tests = True
    
    # Determine risk level
    risk_score = 0
    if gpa_below_threshold:
        risk_score += 2
    if low_attendance:
        risk_score += 2
    if missing_assignments > 3:
        risk_score += 1
    if failing_tests:
        risk_score += 2
    
    if risk_score >= 5:
        risk_level = 'high'
    elif risk_score >= 3:
        risk_level = 'medium'
    elif risk_score >= 1:
        risk_level = 'low'
    else:
        risk_level = 'none'
    
    return {
        'student_id': student_id,
        'course_id': course_id,
        'risk_level': risk_level,
        'risk_factors': risk_factors,
        'gpa_below_threshold': gpa_below_threshold,
        'low_attendance': low_attendance,
        'missing_assignments': missing_assignments,
        'failing_tests': failing_tests,
        'risk_score': risk_score
    }

def batch_assess_risks(course_id):
    """
    Assess risk for all students in a course.
    Used for bulk risk assessment and reporting.
    """
    enrollments = Enrollment.query.filter_by(course_id=course_id, status='active').all()
    results = []
    
    for enrollment in enrollments:
        result = assess_student_risk(enrollment.student_id, course_id)
        results.append(result)
    
    return results

def get_performance_metrics(student_id):
    """Get comprehensive performance metrics for a student"""
    student = Student.query.get(student_id)
    if not student:
        return None
    
    # GPA trend
    grades = Grade.query.filter_by(student_id=student_id).all()
    gpa_history = [{'date': g.created_at, 'gpa': g.gpa_points} for g in grades]
    
    # Attendance by course
    attendance = Attendance.query.filter_by(student_id=student_id).all()
    courses = set([a.course_id for a in attendance])
    
    attendance_by_course = {}
    for course_id in courses:
        course_attendance = [a for a in attendance if a.course_id == course_id]
        present = sum(1 for a in course_attendance if a.status == 'present')
        rate = (present / len(course_attendance) * 100) if course_attendance else 0
        attendance_by_course[course_id] = {
            'total': len(course_attendance),
            'present': present,
            'rate': round(rate, 2)
        }
    
    # Assignment completion
    submissions = Submission.query.filter_by(student_id=student_id).all()
    completed = sum(1 for s in submissions if s.status in ['submitted', 'graded'])
    completion_rate = (completed / len(submissions) * 100) if submissions else 0
    
    return {
        'student_id': student_id,
        'name': f"{student.first_name} {student.last_name}",
        'gpa': student.gpa,
        'gpa_history': gpa_history,
        'attendance_by_course': attendance_by_course,
        'assignment_completion_rate': round(completion_rate, 2),
        'total_assignments': len(submissions),
        'completed_assignments': completed
    }
