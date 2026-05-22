#!/usr/bin/env python3
"""
Seed all existing students from the Excel dataset into the User table.
- Username: student_id (from Excel)
- Password: student_id (from Excel)
- Email: auto-generated from student_id
- Full Name: student_name (from Excel)
- Also creates StudentRecord with all academic data
"""

import pandas as pd
from app import create_app
from models.db_models import db, User, StudentRecord

def seed_existing_students():
    """Load all students from Excel and create User and StudentRecord accounts"""
    
    app = create_app()
    
    # Read Excel file
    excel_path = 'data/clean_student_dataset.xlsx'
    df = pd.read_excel(excel_path)
    
    print(f"Reading {len(df)} student records from Excel...")
    
    with app.app_context():
        created_count = 0
        existing_count = 0
        error_count = 0
        
        for idx, row in df.iterrows():
            try:
                student_id = str(row['student_id']).strip()
                student_name = str(row['student_name']).strip()
                
                # Check if user already exists
                existing_user = User.query.filter_by(student_id=student_id).first()
                if existing_user:
                    existing_count += 1
                    continue
                
                # Auto-generate email from student_id
                email = f"{student_id.lower()}@student.local"
                username = student_id
                password = student_id  # Password is the student_id
                
                # Create new user
                user = User(
                    email=email,
                    username=username,
                    full_name=student_name,
                    student_id=student_id,
                    role='student',
                    is_active=True,
                    is_verified=True  # Auto-verify since from dataset
                )
                user.set_password(password)
                
                db.session.add(user)
                db.session.flush()  # Flush to get user ID
                
                # Create StudentRecord with all data from Excel
                student_record = StudentRecord(
                    user_id=user.id,
                    student_id=student_id,
                    student_name=student_name,
                    gender=str(row.get('gender', 'Other')).strip(),
                    age=int(row.get('age', 20)),
                    study_hours=int(row.get('study_hours', 0)),
                    attendance_percentage=float(row.get('attendance_percentage', 0)),
                    internal_marks=float(row.get('internal_marks', 0)),
                    assignment_score=float(row.get('assignment_score', 0)),
                    previous_sem_marks=float(row.get('previous_sem_marks', 0)),
                    class_participation=str(row.get('class_participation', 'No')).strip(),
                    extracurricular_activity=str(row.get('extracurricular_activity', 'No')).strip(),
                    final_exam_marks=float(row.get('final_exam_marks', 0)),
                    result=str(row.get('result', 'Pass')).strip()
                )
                
                db.session.add(student_record)
                created_count += 1
                
                # Commit every 50 users
                if created_count % 50 == 0:
                    db.session.commit()
                    print(f"Created {created_count} users with student records...")
                
            except Exception as e:
                print(f"Error processing student {idx} ({student_id}): {str(e)}")
                error_count += 1
                db.session.rollback()
                continue
        
        # Final commit
        db.session.commit()
        
        print(f"\nSeeding Complete:")
        print(f"  New users created: {created_count}")
        print(f"  Student records created: {created_count}")
        print(f"  Already existed: {existing_count}")
        print(f"  Errors: {error_count}")
        print(f"  Total in Excel: {len(df)}")
        print(f"\nLogin Format:")
        print(f"  Username: student_id (e.g., LYA100)")
        print(f"  Password: student_id (e.g., LYA100)")

if __name__ == '__main__':
    seed_existing_students()
