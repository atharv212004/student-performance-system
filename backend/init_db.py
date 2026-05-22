#!/usr/bin/env python3
"""
Quick Initialize - Create database, demo users, and test student records
"""

import sys

def init_database():
    """Initialize database with demo users and test student record"""
    print("\n" + "="*70)
    print("📊 INITIALIZING DATABASE")
    print("="*70)
    
    try:
        print("\n1️⃣  Creating Flask app...")
        from app import create_app
        from models.db_models import db, User, StudentRecord
        
        app = create_app()
        
        with app.app_context():
            print("   ✅ App created")
            
            print("\n2️⃣  Creating database tables...")
            db.create_all()
            print("   ✅ Database tables created")
            
            print("\n3️⃣  Creating demo users...")
            
            demo_users = [
                {
                    'email': 'admin@demo.com',
                    'username': 'admin',
                    'password': 'admin123',
                    'role': 'admin',
                    'full_name': 'System Administrator'
                },
                {
                    'email': 'faculty@demo.com',
                    'username': 'faculty',
                    'password': 'faculty123',
                    'role': 'faculty',
                    'full_name': 'Dr. Faculty Member'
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
            
            created_count = 0
            for user_data in demo_users:
                existing = User.query.filter_by(email=user_data['email']).first()
                
                if not existing:
                    user = User(
                        email=user_data['email'],
                        username=user_data['username'],
                        role=user_data['role'],
                        full_name=user_data['full_name'],
                        student_id=user_data.get('student_id'),
                        is_active=True,
                        is_verified=(user_data['role'] != 'faculty')
                    )
                    user.set_password(user_data['password'])
                    db.session.add(user)
                    created_count += 1
                    print(f"   ✅ Created {user_data['role']}: {user_data['email']}")
                else:
                    print(f"   ⏭️  Exists: {user_data['email']}")
            
            db.session.commit()
            
            print("\n4️⃣  Creating test student record...")
            
            # Get the student user
            student_user = User.query.filter_by(email='john@student.io').first()
            
            # Check if student record exists
            existing_record = StudentRecord.query.filter_by(user_id=student_user.id).first()
            
            if not existing_record:
                # Create a sample student record with realistic data
                student_record = StudentRecord(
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
                db.session.add(student_record)
                db.session.commit()
                print("   ✅ Created test student record for John Student")
                print("      - ID: STU001")
                print("      - Overall Score: 81/100")
                print("      - Attendance: 85%")
                print("      - Status: Pass")
            else:
                print("   ⏭️  Student record already exists")
            
            print(f"\n5️⃣  Verification:")
            total_users = User.query.count()
            total_records = StudentRecord.query.count()
            print(f"   📊 Total users in database: {total_users}")
            print(f"   📊 Total student records: {total_records}")
            
            for user in User.query.all():
                role_badge = "👨‍💼" if user.role == "admin" else "👨‍🏫" if user.role == "faculty" else "🎓"
                print(f"      {role_badge} {user.email} ({user.role})")
            
            if total_records > 0:
                print(f"\n   📚 Student Records:")
                for record in StudentRecord.query.all():
                    print(f"      - {record.student_name} (ID: {record.student_id})")
                    print(f"        Marks: {record.final_exam_marks}/100 | Result: {record.result}")
            
            print("\n" + "="*70)
            print("✅ DATABASE INITIALIZED SUCCESSFULLY!")
            print("="*70)
            
            return True
            
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    success = init_database()
    sys.exit(0 if success else 1)
