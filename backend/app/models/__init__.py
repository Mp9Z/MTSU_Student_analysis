from app import db
from datetime import datetime
import uuid

class Student(db.Model):
    """Student model"""
    __tablename__ = 'students'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    student_id = db.Column(db.String(50), unique=True, nullable=False, index=True)
    roll_no = db.Column(db.String(50), unique=True, nullable=True)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=True)
    major = db.Column(db.String(100))
    gpa = db.Column(db.Float, default=0.0)
    enrollment_date = db.Column(db.DateTime, default=datetime.utcnow)
    is_active = db.Column(db.Boolean, default=True)
    risk_level = db.Column(db.String(20), default='none')  # none, low, medium, high
    
    # Academic Performance Fields
    quiz_marks = db.Column(db.Float, nullable=True)  # Out of 15
    assignment_marks = db.Column(db.Float, nullable=True)  # Out of 15
    mid_term_marks = db.Column(db.Float, nullable=True)  # Out of 45
    sessional_total = db.Column(db.Float, nullable=True)  # Out of 75
    final_exam_marks = db.Column(db.Float, nullable=True)  # Out of 75
    total_marks = db.Column(db.Float, nullable=True)  # Out of 150
    percentage = db.Column(db.Float, nullable=True)
    letter_grade = db.Column(db.String(3), nullable=True)  # A, B+, B, C, F, etc.
    grade_point = db.Column(db.Float, nullable=True)  # GP value
    performance_level = db.Column(db.String(20), default='average')  # excellent, good, average, poor
    
    # Relationships
    enrollments = db.relationship('Enrollment', backref='student', lazy=True, cascade='all, delete-orphan')
    grades = db.relationship('Grade', backref='student', lazy=True, cascade='all, delete-orphan')
    attendance = db.relationship('Attendance', backref='student', lazy=True, cascade='all, delete-orphan')
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Student {self.student_id}: {self.first_name} {self.last_name}>'

class Course(db.Model):
    """Course model"""
    __tablename__ = 'courses'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    course_code = db.Column(db.String(50), unique=True, nullable=False, index=True)
    course_name = db.Column(db.String(200), nullable=False)
    instructor = db.Column(db.String(100), nullable=False)
    section = db.Column(db.String(10), nullable=False)
    semester = db.Column(db.String(20), nullable=False)  # e.g., "Spring2024"
    credits = db.Column(db.Integer, default=3)
    capacity = db.Column(db.Integer)
    
    # Relationships
    enrollments = db.relationship('Enrollment', backref='course', lazy=True, cascade='all, delete-orphan')
    assignments = db.relationship('Assignment', backref='course', lazy=True, cascade='all, delete-orphan')
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Course {self.course_code}-{self.section}>'

class Enrollment(db.Model):
    """Enrollment model - links students to courses"""
    __tablename__ = 'enrollments'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    student_id = db.Column(db.String(36), db.ForeignKey('students.id'), nullable=False)
    course_id = db.Column(db.String(36), db.ForeignKey('courses.id'), nullable=False)
    enrollment_date = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), default='active')  # active, dropped, completed
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    db.UniqueConstraint('student_id', 'course_id', name='unique_student_course')
    
    def __repr__(self):
        return f'<Enrollment {self.student_id} in {self.course_id}>'

class Assignment(db.Model):
    """Assignment model"""
    __tablename__ = 'assignments'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    course_id = db.Column(db.String(36), db.ForeignKey('courses.id'), nullable=False)
    assignment_name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    due_date = db.Column(db.DateTime, nullable=False)
    total_points = db.Column(db.Float, default=100.0)
    assignment_type = db.Column(db.String(50))  # homework, quiz, project, exam, etc
    
    # Relationships
    submissions = db.relationship('Submission', backref='assignment', lazy=True, cascade='all, delete-orphan')
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Assignment {self.assignment_name}>'

class Submission(db.Model):
    """Submission model - tracks assignment submissions"""
    __tablename__ = 'submissions'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    assignment_id = db.Column(db.String(36), db.ForeignKey('assignments.id'), nullable=False)
    student_id = db.Column(db.String(36), db.ForeignKey('students.id'), nullable=False)
    submitted_at = db.Column(db.DateTime)
    points_earned = db.Column(db.Float)
    status = db.Column(db.String(20), default='pending')  # pending, submitted, graded, missing
    feedback = db.Column(db.Text)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Submission {self.student_id} for {self.assignment_id}>'

class Grade(db.Model):
    """Grade model"""
    __tablename__ = 'grades'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    student_id = db.Column(db.String(36), db.ForeignKey('students.id'), nullable=False)
    course_id = db.Column(db.String(36), db.ForeignKey('courses.id'), nullable=False)
    letter_grade = db.Column(db.String(2))  # A, B, C, D, F
    numeric_grade = db.Column(db.Float)  # 0-100
    gpa_points = db.Column(db.Float)  # 4.0 scale
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Grade {self.student_id}: {self.letter_grade}>'

class Attendance(db.Model):
    """Attendance model"""
    __tablename__ = 'attendance'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    student_id = db.Column(db.String(36), db.ForeignKey('students.id'), nullable=False)
    course_id = db.Column(db.String(36), db.ForeignKey('courses.id'), nullable=False)
    attendance_date = db.Column(db.DateTime, nullable=False)
    status = db.Column(db.String(20), nullable=False)  # present, absent, tardy, excused
    notes = db.Column(db.Text)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Attendance {self.student_id}: {self.status}>'

class RiskAssessment(db.Model):
    """Risk assessment model - tracks at-risk student flags"""
    __tablename__ = 'risk_assessments'
    
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    student_id = db.Column(db.String(36), db.ForeignKey('students.id'), nullable=False)
    course_id = db.Column(db.String(36), db.ForeignKey('courses.id'), nullable=False)
    risk_level = db.Column(db.String(20), nullable=False)  # low, medium, high
    risk_factors = db.Column(db.JSON)  # array of risk factors
    gpa_below_threshold = db.Column(db.Boolean, default=False)
    low_attendance = db.Column(db.Boolean, default=False)
    missing_assignments = db.Column(db.Integer, default=0)
    failing_tests = db.Column(db.Boolean, default=False)
    flagged_date = db.Column(db.DateTime, default=datetime.utcnow)
    assessment_date = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<RiskAssessment {self.student_id}: {self.risk_level}>'
