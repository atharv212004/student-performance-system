#!/usr/bin/env python3
"""Direct script to load clean_student_dataset.xlsx into database"""

import sys
import pandas as pd
from app import create_app
from models.db_models import db, User, StudentRecord

def main():
    app = create_app()
    
    with app.app_context():
        print("[*] Reading Excel file...")
        df = pd.read_excel('data/clean_student_dataset.xlsx')
        print(f"[+] Loaded {len(df)} rows")
        
        # Get faculty user to associate records
        faculty = User.query.filter_by(email='faculty@demo.com').first()
        if not faculty:
            print("[-] Faculty user not found!")
            return False
        
        print(f"[+] Faculty user found: {faculty.full_name}")
        
        # Get existing student IDs
        existing_ids = set(r.student_id for r in StudentRecord.query.all())
        print(f"[+] Existing records: {len(existing_ids)}")
        
        # Insert new records
        new_count = 0
        for idx, row in df.iterrows():
            student_id = str(row['student_id']).strip()
            
            if student_id in existing_ids:
                continue
            
            try:
                record = StudentRecord(
                    user_id=faculty.id,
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
                    result=str(row['result']).strip()
                )
                db.session.add(record)
                new_count += 1
                existing_ids.add(student_id)
                
                if new_count % 100 == 0:
                    try:
                        db.session.commit()
                        print(f"[+] Inserted {new_count} records...")
                    except Exception as commit_err:
                        db.session.rollback()
                        print(f"[-] Commit error: {str(commit_err)[:50]}")
                        break
            except Exception as e:
                db.session.rollback()
                print(f"[-] Error at row {idx}: {str(e)[:50]}")
                continue
        
        # Final commit
        try:
            db.session.commit()
        except Exception as e:
            db.session.rollback()
            print(f"[-] Final commit failed: {e}")
        
        total = StudentRecord.query.count()
        print(f"\n[+] SUCCESS!")
        print(f"[+] Total records in DB: {total}")
        
        # Statistics
        pass_count = StudentRecord.query.filter_by(result='Pass').count()
        fail_count = StudentRecord.query.filter_by(result='Fail').count()
        print(f"[+] Pass: {pass_count}, Fail: {fail_count}")
        
        return True

if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(f"[-] Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
