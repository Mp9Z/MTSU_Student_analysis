#!/usr/bin/env python
"""
Database setup and initialization script
This script creates the database, tables, and seeds initial data
"""
import os
import sys
from pathlib import Path

# Add backend directory to path
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

def main():
    """Main setup function"""
    print("=" * 80)
    print("MTSU Student Analytics - Database Setup")
    print("=" * 80)
    
    # Step 1: Create Flask app
    print("\n[1/4] Initializing Flask application...")
    from app import create_app, db
    
    app = create_app()
    
    with app.app_context():
        # Step 2: Create database tables
        print("[2/4] Creating database tables...")
        try:
            db.create_all()
            print("     ✓ Database tables created successfully")
        except Exception as e:
            print(f"     ✗ Error creating tables: {str(e)}")
            print("     Make sure PostgreSQL is running and database exists!")
            print("\n     To create the database, run:")
            print("     psql -U postgres -c \"CREATE DATABASE mtsu_student_analytics;\"")
            sys.exit(1)
        
        # Step 3: Seed data from Excel
        print("\n[3/4] Seeding data from Excel file...")
        print("     This may take a minute...")
        try:
            from seed_from_excel import seed_database as seed_from_excel
            # We need to run this separately since it has its own app context
        except ImportError:
            print("     ✗ Could not import seeding function")
            sys.exit(1)
        
        # Step 4: Display summary
        print("\n[4/4] Setup Complete!")
        print("=" * 80)
        print("\nDatabase Information:")
        print("  Database: mtsu_student_analytics")
        print("  Tables Created:")
        
        from app.models import Student, Course, Enrollment, Assignment, Submission, Grade, Attendance, RiskAssessment
        models = [Student, Course, Enrollment, Assignment, Submission, Grade, Attendance, RiskAssessment]
        for model in models:
            print(f"    - {model.__tablename__}")
        
        print("\nNext Steps:")
        print("  1. Load data into database:")
        print("     python seed_from_excel.py")
        print("")
        print("  2. Start backend server:")
        print("     python run.py")
        print("")
        print("  3. In another terminal, start frontend:")
        print("     cd ../frontend && npm start")
        print("")
        print("=" * 80)

if __name__ == '__main__':
    main()
