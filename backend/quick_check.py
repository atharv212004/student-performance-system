from app import create_app
from models.db_models import db, User, StudentRecord

app = create_app()
with app.app_context():
    # Check if LYA100 exists
    lya100 = User.query.filter_by(username='LYA100').first()
    if lya100:
        print(f'>>> LYA100 User ID: {lya100.id}')
        sr = StudentRecord.query.filter_by(user_id=lya100.id).first()
        if sr:
            print(f'>>> SUCCESS: StudentRecord found!')
            print(f'>>> Student Name: {sr.student_name}')
            print(f'>>> Student ID: {sr.student_id}')
            print(f'>>> Attendance: {sr.attendance_percentage}%')
        else:
            print(f'>>> ERROR: StudentRecord NOT found for user_id={lya100.id}')
    else:
        print('>>> ERROR: LYA100 user does not exist')

