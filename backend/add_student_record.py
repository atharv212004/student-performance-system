#!/usr/bin/env python3
"""
Add test student record to database
"""

from app import create_app
from models.db_models import db, User, StudentRecord

app = create_app()

with app.app_context():
    print("Checking for student record...")
    
    # Get student user
    student_user = User.query.filter_by(email='john@student.io').first()
    
    if not student_user:
        print("ERROR: Student user not found. Run init_db.py first")
        exit(1)
    
    print(f"Found student user: {student_user.full_name}")
    
    # Check if record exists
    existing = StudentRecord.query.filter_by(user_id=student_user.id).first()
    
    if existing:
        print("Student record already exists")
        exit(0)
    
    # Create student record
    print("Creating student record...")
    record = StudentRecord(
        user_id=student_user.id,
        student_id='STU001',
        student_name='John Student',
        gender='Male',
        age=20,
        study_hours=28,
        attendance_percentage=85,
        internal_marks=80,
        assignment_score=82,
        previous_sem_marks=78,
        class_participation='Yes',
        extracurricular_activity='Yes',
        final_exam_marks=81,
        result='Pass'
    )
    
    db.session.add(record)
    db.session.commit()
    
    print("✅ Student record created successfully!")
    print(f"   Name: {record.student_name}")
    print(f"   ID: {record.student_id}")
    print(f"   Final Exam: {record.final_exam_marks}/100")
    print(f"   Result: {record.result}")
