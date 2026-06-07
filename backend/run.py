#!/usr/bin/env python
"""Flask app entry point"""
import os
from app import create_app, db

app = create_app()

@app.shell_context_processor
def make_shell_context():
    """Add database to shell context"""
    from app.models import Student, Course, Enrollment, Grade, Attendance, Assignment, Submission, RiskAssessment
    return {
        'db': db,
        'Student': Student,
        'Course': Course,
        'Enrollment': Enrollment,
        'Grade': Grade,
        'Attendance': Attendance,
        'Assignment': Assignment,
        'Submission': Submission,
        'RiskAssessment': RiskAssessment
    }

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
