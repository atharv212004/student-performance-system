#!/usr/bin/env python3
"""
Data Loading & System Setup Script
Loads clean_student_dataset.xlsx into the database and sets up demo users
"""

import os
import sys
import pandas as pd
from datetime import datetime

def load_dataset_to_database():
    """Load the clean_student_dataset.xlsx into the database"""
    
    print("\n" + "="*70)
    print("📊 STUDENT PERFORMANCE SYSTEM - DATA LOADING")
    print("="*70)
    
    try:
        # Import Flask app components
        print("\n1️⃣  Loading application...")
        from app import create_app
        from models.db_models import db, User, StudentRecord
        
        app = create_app()
        
        with app.app_context():
            print("   ✅ Flask app initialized")
            
            # Step 1: Check/Create Demo Users
            print("\n2️⃣  Setting up demo users...")
            
            demo_users = [
                {
                    'email': 'admin@demo.com',
                    'username': 'admin',
                    'password': 'admin123',
                    'role': 'admin',
                    'full_name': 'Admin User'
                },
                {
                    'email': 'faculty@demo.com',
                    'username': 'faculty',
                    'password': 'faculty123',
                    'role': 'faculty',
                    'full_name': 'Faculty Member'
                },
                {
                    'email': 'john@student.io',
                    'username': 'STU001',
                    'password': 'john@student.io',
                    'role': 'student',
                    'full_name': 'John Student',
                    'student_id': 'STU001'
                }
            ]
            
            existing_emails = [u.email for u in User.query.all()]
            
            for user_data in demo_users:
                if user_data['email'] not in existing_emails:
                    new_user = User(
                        email=user_data['email'],
                        username=user_data['username'],
                        role=user_data['role'],
                        full_name=user_data['full_name'],
                        student_id=user_data.get('student_id'),
                        is_active=True,
                        is_verified=(user_data['role'] != 'faculty')  # Faculty needs verification
                    )
                    new_user.set_password(user_data['password'])
                    db.session.add(new_user)
                    print(f"   ✅ Created {user_data['role']}: {user_data['email']}")
                else:
                    print(f"   ⏭️  Skipped (exists): {user_data['email']}")
            
            db.session.commit()
            print("   ✅ Demo users configured")
            
            # Step 2: Load Dataset
            print("\n3️⃣  Loading dataset from clean_student_dataset.xlsx...")
            
            dataset_path = 'data/clean_student_dataset.xlsx'
            if not os.path.exists(dataset_path):
                print(f"   ❌ Dataset not found at {dataset_path}")
                print(f"   📍 Current directory: {os.getcwd()}")
                print(f"   📁 Available files: {os.listdir('data') if os.path.exists('data') else 'data folder not found'}")
                return False
            
            # Load Excel file
            df = pd.read_excel(dataset_path)
            print(f"   ✅ Loaded {len(df)} rows from dataset")
            
            # Verify required columns
            required_columns = [
                'student_id', 'student_name', 'gender', 'age', 'study_hours',
                'attendance_percentage', 'internal_marks', 'assignment_score',
                'previous_sem_marks', 'class_participation', 'extracurricular_activity',
                'final_exam_marks', 'result'
            ]
            
            missing_columns = [col for col in required_columns if col not in df.columns]
            if missing_columns:
                print(f"   ❌ Missing columns: {missing_columns}")
                return False
            
            print(f"   ✅ All required columns present")
            
            # Get faculty user for association
            faculty_user = User.query.filter_by(email='faculty@demo.com').first()
            if not faculty_user:
                print("   ❌ Faculty user not found")
                return False
            
            # Step 3: Insert Student Records
            print("\n4️⃣  Inserting student records into database...")
            
            # Check existing records
            existing_student_ids = [r.student_id for r in StudentRecord.query.all()]
            new_records = 0
            skipped_records = 0
            
            for idx, row in df.iterrows():
                student_id = str(row['student_id']).strip()
                
                if student_id in existing_student_ids:
                    skipped_records += 1
                    continue
                
                try:
                    # Create student record
                    student_record = StudentRecord(
                        user_id=faculty_user.id,
                        student_id=student_id,
                        student_name=str(row['student_name']).strip(),
                        gender=str(row['gender']).strip(),
                        age=int(row['age']),
                        study_hours=int(row['study_hours']),
                        attendance_percentage=int(row['attendance_percentage']),
                        internal_marks=int(row['internal_marks']),
                        assignment_score=int(row['assignment_score']),
                        previous_sem_marks=int(row['previous_sem_marks']),
                        class_participation=str(row['class_participation']).strip(),
                        extracurricular_activity=str(row['extracurricular_activity']).strip(),
                        final_exam_marks=int(row['final_exam_marks']),
                        result=str(row['result']).strip() if pd.notna(row['result']) else None
                    )
                    db.session.add(student_record)
                    new_records += 1
                    
                    # Show progress
                    if (new_records) % 10 == 0:
                        print(f"   📝 Processed {new_records} records...", end='\r')
                        
                except Exception as e:
                    print(f"\n   ⚠️  Error processing row {idx}: {e}")
                    continue
            
            # Commit all changes
            db.session.commit()
            
            print(f"\n   ✅ Added {new_records} new student records")
            if skipped_records > 0:
                print(f"   ⏭️  Skipped {skipped_records} existing records")
            
            # Step 4: Display Statistics
            print("\n5️⃣  Database Statistics:")
            
            total_students = StudentRecord.query.count()
            pass_count = StudentRecord.query.filter_by(result='Pass').count()
            fail_count = StudentRecord.query.filter_by(result='Fail').count()
            
            print(f"   📊 Total student records: {total_students}")
            print(f"   ✅ Pass: {pass_count}")
            print(f"   ❌ Fail: {fail_count}")
            if total_students > 0:
                print(f"   📈 Pass rate: {(pass_count/total_students)*100:.1f}%")
            
            # Display sample record
            sample = StudentRecord.query.first()
            if sample:
                print(f"\n   📌 Sample Record:")
                print(f"      ID: {sample.student_id}")
                print(f"      Name: {sample.student_name}")
                print(f"      Attendance: {sample.attendance_percentage}%")
                print(f"      Final Exam: {sample.final_exam_marks}/100")
                print(f"      Result: {sample.result}")
            
            # Display demo users
            print(f"\n6️⃣  Demo Credentials:")
            print(f"   🔐 ADMIN:")
            print(f"      Email: admin@demo.com")
            print(f"      Password: admin123")
            print(f"\n   🔐 FACULTY:")
            print(f"      Email: faculty@demo.com")
            print(f"      Password: faculty123")
            print(f"\n   🔐 STUDENT:")
            print(f"      Email: john@student.io")
            print(f"      Password: john@student.io")
            
            print("\n" + "="*70)
            print("✅ SETUP COMPLETE!")
            print("="*70)
            print("\n📝 Next Steps:")
            print("   1. Start backend: python app.py")
            print("   2. Start frontend: npm run dev")
            print("   3. Login with credentials above")
            print("   4. Student: View personal performance graphs")
            print("   5. Faculty: View all student analytics")
            print("   6. Admin: View system insights")
            
            return True
            
    except ImportError as e:
        print(f"\n❌ Import Error: {e}")
        print("\nMake sure you're in the backend directory and dependencies are installed:")
        print("   pip install -r requirements.txt")
        return False
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    success = load_dataset_to_database()
    sys.exit(0 if success else 1)
