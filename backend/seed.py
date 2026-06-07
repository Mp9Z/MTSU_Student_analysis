"""
Seed script to populate initial data
Run with: python seed.py
"""
from app import create_app, db
from app.models import Student, Course, Enrollment, Assignment, Grade
from datetime import datetime, timedelta
import random

app = create_app()

def seed_database():
    """Seed database with sample data"""
    with app.app_context():
        # Clear existing data
        db.drop_all()
        db.create_all()
        
        print("Creating sample courses...")
        courses = [
            Course(
                course_code="CS101",
                course_name="Intro to Computer Science",
                instructor="Dr. Smith",
                section="01",
                semester="Spring2024",
                credits=3,
                capacity=30
            ),
            Course(
                course_code="MATH201",
                course_name="Calculus I",
                instructor="Dr. Johnson",
                section="02",
                semester="Spring2024",
                credits=4,
                capacity=25
            ),
            Course(
                course_code="ENG102",
                course_name="English Composition",
                instructor="Prof. Williams",
                section="03",
                semester="Spring2024",
                credits=3,
                capacity=20
            ),
        ]
        
        for course in courses:
            db.session.add(course)
        db.session.commit()
        print(f"Created {len(courses)} courses")
        
        print("Creating sample students...")
        students = []
        first_names = ["John", "Jane", "Michael", "Emily", "David", "Sarah", "James", "Lisa"]
        last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis"]
        majors = ["Computer Science", "Mathematics", "Engineering", "Business", "Biology"]
        
        for i in range(30):
            student = Student(
                student_id=f"A{1000000 + i}",
                first_name=random.choice(first_names),
                last_name=random.choice(last_names),
                email=f"student{i}@mtsu.edu",
                major=random.choice(majors),
                gpa=round(random.uniform(2.0, 4.0), 2),
                is_active=True
            )
            students.append(student)
            db.session.add(student)
        
        db.session.commit()
        print(f"Created {len(students)} students")
        
        print("Creating enrollments...")
        for student in students[:20]:
            for course in courses:
                enrollment = Enrollment(
                    student_id=student.id,
                    course_id=course.id,
                    status='active'
                )
                db.session.add(enrollment)
        
        db.session.commit()
        print("Created enrollments")
        
        print("Creating assignments...")
        for course in courses:
            for i in range(5):
                assignment = Assignment(
                    course_id=course.id,
                    assignment_name=f"Assignment {i+1}",
                    description=f"This is assignment {i+1} for {course.course_name}",
                    due_date=datetime.utcnow() + timedelta(days=7+i*7),
                    total_points=100,
                    assignment_type=random.choice(['homework', 'quiz', 'project', 'exam'])
                )
                db.session.add(assignment)
        
        db.session.commit()
        print("Created assignments")
        
        print("Creating grades...")
        for student in students[:20]:
            for course in courses:
                grade = Grade(
                    student_id=student.id,
                    course_id=course.id,
                    numeric_grade=round(random.uniform(60, 100), 1),
                    letter_grade=random.choice(['A', 'B', 'C', 'D', 'F']),
                    gpa_points=round(random.uniform(0.0, 4.0), 1)
                )
                db.session.add(grade)
        
        db.session.commit()
        print("Created grades")
        
        print("\n✅ Database seeded successfully!")
        print(f"- {len(courses)} courses")
        print(f"- {len(students)} students")
        print(f"- {len(enrollments)} enrollments")

if __name__ == '__main__':
    seed_database()
