#!/usr/bin/env python
"""
Seed script to import student data from Excel file into the database
"""
import pandas as pd
import sys
import os
from datetime import datetime
from sqlalchemy.exc import IntegrityError

# Add parent directory to path
sys.path.insert(0, os.path.dirname(__file__))

from app import create_app, db
from app.models import Student

def determine_performance_level(percentage):
    """Determine performance level based on percentage"""
    if percentage is None or pd.isna(percentage):
        return 'average'
    if percentage >= 80:
        return 'excellent'
    elif percentage >= 70:
        return 'good'
    elif percentage >= 50:
        return 'average'
    else:
        return 'poor'

def determine_risk_level(percentage, gpa):
    """Determine risk level based on performance metrics"""
    if percentage is None or pd.isna(percentage) or gpa is None or pd.isna(gpa):
        return 'medium'
    
    risk_score = 0
    
    # GPA threshold check
    if gpa < 2.0:
        risk_score += 2
    elif gpa < 2.5:
        risk_score += 1
    
    # Percentage/Performance check
    if percentage < 50:
        risk_score += 3
    elif percentage < 60:
        risk_score += 2
    elif percentage < 70:
        risk_score += 1
    
    # Determine risk level
    if risk_score >= 4:
        return 'high'
    elif risk_score >= 2:
        return 'medium'
    else:
        return 'low'

def seed_database():
    """Main seed function"""
    
    app = create_app()
    
    with app.app_context():
        print("Starting database seeding...")
        print("=" * 80)
        
        # Read Excel file
        excel_file = r'C:\Users\mahen\Downloads\archive\Univeristy_Results.xls'
        
        try:
            # Read Sessional sheet
            print("\nReading Sessional data...")
            sessional_df = pd.read_excel(excel_file, sheet_name='Sessional', header=None)
            
            # Read Final sheet
            print("Reading Final data...")
            final_df = pd.read_excel(excel_file, sheet_name='Final', header=None)
            
            # Process Sessional data
            print("\nProcessing Sessional sheet...")
            # Skip header rows
            sessional_data = {}
            for idx, row in sessional_df.iterrows():
                if idx < 2:  # Skip header rows
                    continue
                
                roll_no = row[0]
                name = row[1]
                quiz = row[2]
                assignment = row[5]
                mid_term = row[8]
                total_sessional = row[9]
                
                # Skip rows with NaN roll_no or names
                if pd.isna(roll_no) or pd.isna(name) or roll_no == 'Roll No':
                    continue
                
                try:
                    roll_no = str(int(roll_no))  # Convert to int then back to string to clean
                except:
                    continue
                
                sessional_data[roll_no] = {
                    'name': name,
                    'quiz': float(quiz) if not pd.isna(quiz) else None,
                    'assignment': float(assignment) if not pd.isna(assignment) else None,
                    'mid_term': float(mid_term) if not pd.isna(mid_term) else None,
                    'sessional_total': float(total_sessional) if not pd.isna(total_sessional) else None
                }
            
            print(f"Loaded {len(sessional_data)} students from Sessional sheet")
            
            # Process Final data
            print("\nProcessing Final sheet...")
            students_created = 0
            students_updated = 0
            students_failed = 0
            
            for idx, row in final_df.iterrows():
                if idx < 2:  # Skip header rows
                    continue
                
                roll_no = row[0]
                name = row[1]
                total_marks = row[2]
                percentage = row[6]
                letter_grade = row[7]
                gpa = row[8]
                
                # Skip rows with NaN roll_no or names
                if pd.isna(roll_no) or pd.isna(name) or roll_no == 'Roll No.':
                    continue
                
                try:
                    roll_no = str(int(roll_no))  # Clean roll_no
                except:
                    continue
                
                try:
                    # Get sessional data if available
                    sess_data = sessional_data.get(roll_no, {})
                    
                    # Parse name
                    name_parts = str(name).strip().split()
                    if len(name_parts) >= 2:
                        first_name = ' '.join(name_parts[:-1])
                        last_name = name_parts[-1]
                    else:
                        first_name = str(name)
                        last_name = "Student"
                    
                    # Check if student already exists
                    existing_student = Student.query.filter_by(roll_no=roll_no).first()
                    
                    if existing_student:
                        # Update existing student
                        existing_student.first_name = first_name
                        existing_student.last_name = last_name
                        existing_student.quiz_marks = sess_data.get('quiz')
                        existing_student.assignment_marks = sess_data.get('assignment')
                        existing_student.mid_term_marks = sess_data.get('mid_term')
                        existing_student.sessional_total = sess_data.get('sessional_total')
                        existing_student.final_exam_marks = float(total_marks) if not pd.isna(total_marks) else None
                        existing_student.total_marks = None  # Will be calculated
                        existing_student.percentage = float(percentage) if not pd.isna(percentage) else None
                        existing_student.letter_grade = str(letter_grade) if not pd.isna(letter_grade) else None
                        existing_student.grade_point = float(gpa) if not pd.isna(gpa) else None
                        existing_student.performance_level = determine_performance_level(
                            float(percentage) if not pd.isna(percentage) else None
                        )
                        existing_student.risk_level = determine_risk_level(
                            float(percentage) if not pd.isna(percentage) else None,
                            float(gpa) if not pd.isna(gpa) else None
                        )
                        students_updated += 1
                    else:
                        # Create new student
                        student = Student(
                            student_id=f"STU{roll_no}",
                            roll_no=roll_no,
                            first_name=first_name,
                            last_name=last_name,
                            email=f"student{roll_no}@university.edu",
                            quiz_marks=sess_data.get('quiz'),
                            assignment_marks=sess_data.get('assignment'),
                            mid_term_marks=sess_data.get('mid_term'),
                            sessional_total=sess_data.get('sessional_total'),
                            final_exam_marks=float(total_marks) if not pd.isna(total_marks) else None,
                            total_marks=None,
                            percentage=float(percentage) if not pd.isna(percentage) else None,
                            letter_grade=str(letter_grade) if not pd.isna(letter_grade) else None,
                            grade_point=float(gpa) if not pd.isna(gpa) else None,
                            performance_level=determine_performance_level(
                                float(percentage) if not pd.isna(percentage) else None
                            ),
                            risk_level=determine_risk_level(
                                float(percentage) if not pd.isna(percentage) else None,
                                float(gpa) if not pd.isna(gpa) else None
                            ),
                            is_active=True
                        )
                        db.session.add(student)
                        students_created += 1
                
                except Exception as e:
                    print(f"Error processing student {roll_no} ({name}): {str(e)}")
                    students_failed += 1
                    continue
            
            # Commit changes
            db.session.commit()
            
            print("\n" + "=" * 80)
            print("DATABASE SEEDING COMPLETE!")
            print("=" * 80)
            print(f"Students Created: {students_created}")
            print(f"Students Updated: {students_updated}")
            print(f"Students Failed: {students_failed}")
            print(f"Total Students in Database: {Student.query.count()}")
            
            # Print performance statistics
            print("\n" + "=" * 80)
            print("PERFORMANCE STATISTICS")
            print("=" * 80)
            
            high_risk = Student.query.filter_by(risk_level='high').count()
            medium_risk = Student.query.filter_by(risk_level='medium').count()
            low_risk = Student.query.filter_by(risk_level='low').count()
            excellent = Student.query.filter_by(performance_level='excellent').count()
            good = Student.query.filter_by(performance_level='good').count()
            average = Student.query.filter_by(performance_level='average').count()
            poor = Student.query.filter_by(performance_level='poor').count()
            
            print(f"\nRisk Levels:")
            print(f"  High Risk (needs immediate intervention): {high_risk}")
            print(f"  Medium Risk (monitor closely): {medium_risk}")
            print(f"  Low Risk (watch for changes): {low_risk}")
            
            print(f"\nPerformance Levels:")
            print(f"  Excellent (80%+): {excellent}")
            print(f"  Good (70-79%): {good}")
            print(f"  Average (50-69%): {average}")
            print(f"  Poor (<50%): {poor}")
            
            # Print average metrics
            avg_percentage = db.session.query(db.func.avg(Student.percentage)).scalar()
            avg_gpa = db.session.query(db.func.avg(Student.grade_point)).scalar()
            
            print(f"\nOverall Metrics:")
            print(f"  Average Percentage: {avg_percentage:.2f}%" if avg_percentage else "  Average Percentage: N/A")
            print(f"  Average GPA: {avg_gpa:.2f}" if avg_gpa else "  Average GPA: N/A")
            
        except Exception as e:
            print(f"ERROR: {str(e)}")
            db.session.rollback()
            sys.exit(1)

if __name__ == '__main__':
    seed_database()
