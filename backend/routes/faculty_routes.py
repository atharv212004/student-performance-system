from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.db_models import db, User, StudentRecord, PredictionLog
from functools import wraps
import pandas as pd
import os
from werkzeug.utils import secure_filename

faculty_bp = Blueprint('faculty', __name__)

def faculty_required(f):
    """Decorator to ensure user has faculty role"""
    @wraps(f)
    @jwt_required()
    def decorated_function(*args, **kwargs):
        user_id = int(get_jwt_identity())
        user = User.query.get(int(user_id))
        
        if not user or user.role not in ['faculty', 'admin']:
            return jsonify({
                'success': False,
                'message': 'Faculty access required'
            }), 403
        
        return f(*args, **kwargs)
    return decorated_function

def allowed_file(filename, allowed_extensions):
    """Check if file extension is allowed"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in allowed_extensions

@faculty_bp.route('/students', methods=['GET'])
@faculty_required
def get_all_students():
    """Get all student records with optional filtering"""
    try:
        # Get query parameters
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 20, type=int)
        search = request.args.get('search', '', type=str)
        result_filter = request.args.get('result', '', type=str)
        
        # Build query
        query = StudentRecord.query
        
        # Apply search filter
        if search:
            query = query.filter(
                db.or_(
                    StudentRecord.student_name.ilike(f'%{search}%'),
                    StudentRecord.student_id.ilike(f'%{search}%')
                )
            )
        
        # Apply result filter
        if result_filter and result_filter in ['Pass', 'Fail']:
            query = query.filter(StudentRecord.result == result_filter)
        
        # Get paginated results
        students = query.order_by(StudentRecord.student_name).paginate(
            page=page, per_page=per_page, error_out=False
        )
        
        # Get statistics
        total_students = StudentRecord.query.count()
        pass_count = StudentRecord.query.filter_by(result='Pass').count()
        fail_count = StudentRecord.query.filter_by(result='Fail').count()
        
        return jsonify({
            'success': True,
            'data': {
                'students': [student.to_dict() for student in students.items],
                'pagination': {
                    'page': page,
                    'per_page': per_page,
                    'total': students.total,
                    'pages': students.pages,
                    'has_next': students.has_next,
                    'has_prev': students.has_prev
                },
                'statistics': {
                    'total_students': total_students,
                    'pass_count': pass_count,
                    'fail_count': fail_count,
                    'pass_rate': round((pass_count / total_students * 100), 2) if total_students > 0 else 0
                }
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': 'Failed to get students',
            'error': str(e)
        }), 500

@faculty_bp.route('/student/<int:student_id>/update', methods=['PUT'])
@faculty_required
def update_student_marks(student_id):
    """Update student marks and information"""
    try:
        data = request.get_json()
        
        # Get student record
        student = StudentRecord.query.get(student_id)
        if not student:
            return jsonify({
                'success': False,
                'message': 'Student not found'
            }), 404
        
        # Update allowed fields
        updatable_fields = [
            'study_hours', 'attendance_percentage', 'internal_marks',
            'assignment_score', 'final_exam_marks', 'class_participation',
            'extracurricular_activity', 'result'
        ]
        
        updated_fields = []
        for field in updatable_fields:
            if field in data:
                old_value = getattr(student, field)
                new_value = data[field]
                
                # Validate numeric fields
                if field in ['study_hours', 'attendance_percentage', 'internal_marks', 
                           'assignment_score', 'final_exam_marks']:
                    if not isinstance(new_value, (int, float)) or new_value < 0:
                        return jsonify({
                            'success': False,
                            'message': f'{field} must be a positive number'
                        }), 400
                    
                    # Validate percentage fields
                    if field == 'attendance_percentage' and new_value > 100:
                        return jsonify({
                            'success': False,
                            'message': 'Attendance percentage cannot exceed 100'
                        }), 400
                    
                    # Validate marks fields (assuming max 100)
                    if field in ['internal_marks', 'assignment_score', 'final_exam_marks'] and new_value > 100:
                        return jsonify({
                            'success': False,
                            'message': f'{field} cannot exceed 100'
                        }), 400
                
                # Validate categorical fields
                if field in ['class_participation', 'extracurricular_activity']:
                    if new_value not in ['Yes', 'No']:
                        return jsonify({
                            'success': False,
                            'message': f'{field} must be "Yes" or "No"'
                        }), 400
                
                if field == 'result' and new_value not in ['Pass', 'Fail', None]:
                    return jsonify({
                        'success': False,
                        'message': 'Result must be "Pass" or "Fail"'
                    }), 400
                
                setattr(student, field, new_value)
                if old_value != new_value:
                    updated_fields.append(field)
        
        if not updated_fields:
            return jsonify({
                'success': False,
                'message': 'No valid fields to update'
            }), 400
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': f'Student updated successfully. Fields updated: {", ".join(updated_fields)}',
            'data': {
                'student': student.to_dict(),
                'updated_fields': updated_fields
            }
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': 'Failed to update student',
            'error': str(e)
        }), 500

@faculty_bp.route('/upload-dataset', methods=['POST'])
@faculty_required
def upload_dataset():
    """Upload and process student dataset (CSV/Excel)"""
    try:
        # Check if file is present
        if 'file' not in request.files:
            return jsonify({
                'success': False,
                'message': 'No file uploaded'
            }), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({
                'success': False,
                'message': 'No file selected'
            }), 400
        
        # Validate file type
        if not allowed_file(file.filename, {'csv', 'xlsx', 'xls'}):
            return jsonify({
                'success': False,
                'message': 'Invalid file type. Only CSV and Excel files are allowed'
            }), 400
        
        # Save file
        filename = secure_filename(file.filename)
        filepath = os.path.join('uploads', filename)
        file.save(filepath)
        
        # Read and process file
        try:
            if filename.endswith('.csv'):
                df = pd.read_csv(filepath)
            else:
                df = pd.read_excel(filepath)

            # Normalize incoming column names to be resilient to common Excel header styles.
            # Example: "Student ID" -> "student_id", "Final Exam Marks" -> "final_exam_marks"
            normalized_columns = {}
            for col in df.columns:
                normalized = str(col).strip().lower().replace(' ', '_').replace('-', '_')
                normalized_columns[col] = normalized
            df = df.rename(columns=normalized_columns)

            # Support common alternate header names from manual or exported sheets
            alias_map = {
                'name': 'student_name',
                'student_name_': 'student_name',
                'class_participation_yn': 'class_participation',
                'class_participation_yes_no': 'class_participation',
                'extra_curricular_activity': 'extracurricular_activity',
                'attendance': 'attendance_percentage',
                'internal': 'internal_marks',
                'assignment': 'assignment_score',
                'previous_semester_marks': 'previous_sem_marks',
                'previous_sem_marks_%': 'previous_sem_marks',
                'final_marks': 'final_exam_marks',
                'final_exam': 'final_exam_marks'
            }
            df = df.rename(columns={k: v for k, v in alias_map.items() if k in df.columns})
            
            # Validate required columns
            required_columns = [
                'student_id', 'student_name', 'gender', 'age', 'study_hours',
                'attendance_percentage', 'internal_marks', 'assignment_score',
                'previous_sem_marks', 'class_participation', 'extracurricular_activity',
                'final_exam_marks'
            ]
            
            missing_columns = [col for col in required_columns if col not in df.columns]
            if missing_columns:
                return jsonify({
                    'success': False,
                    'message': f'Missing required columns: {", ".join(missing_columns)}'
                }), 400
            
            # Process and save records
            added_count = 0
            updated_count = 0
            errors = []

            def to_int(value, field_name, row_num):
                if pd.isna(value):
                    raise ValueError(f"{field_name} is required")
                try:
                    return int(float(value))
                except Exception:
                    raise ValueError(f"{field_name} must be numeric")

            def to_text(value, field_name):
                if pd.isna(value):
                    return ''
                return str(value).strip()
            
            for index, row in df.iterrows():
                try:
                    row_num = index + 2  # +2 for 1-based indexing including header row

                    # Skip completely empty rows
                    if row.isna().all():
                        continue

                    student_id = to_text(row['student_id'], 'student_id')
                    student_name = to_text(row['student_name'], 'student_name')
                    gender = to_text(row['gender'], 'gender')
                    class_participation = to_text(row['class_participation'], 'class_participation')
                    extracurricular_activity = to_text(row['extracurricular_activity'], 'extracurricular_activity')

                    if not student_id or not student_name:
                        raise ValueError('student_id and student_name are required')

                    age = to_int(row['age'], 'age', row_num)
                    study_hours = to_int(row['study_hours'], 'study_hours', row_num)
                    attendance_percentage = to_int(row['attendance_percentage'], 'attendance_percentage', row_num)
                    internal_marks = to_int(row['internal_marks'], 'internal_marks', row_num)
                    assignment_score = to_int(row['assignment_score'], 'assignment_score', row_num)
                    previous_sem_marks = to_int(row['previous_sem_marks'], 'previous_sem_marks', row_num)
                    final_exam_marks = to_int(row['final_exam_marks'], 'final_exam_marks', row_num)

                    # Optional result field normalization
                    result = None
                    if 'result' in df.columns and pd.notna(row['result']):
                        candidate_result = to_text(row['result'], 'result').title()
                        if candidate_result in ['Pass', 'Fail']:
                            result = candidate_result

                    # Check if student already exists
                    existing_student = StudentRecord.query.filter_by(
                        student_id=student_id
                    ).first()
                    
                    if existing_student:
                        # Update existing record
                        existing_student.student_name = student_name
                        existing_student.gender = gender
                        existing_student.age = age
                        existing_student.study_hours = study_hours
                        existing_student.attendance_percentage = attendance_percentage
                        existing_student.internal_marks = internal_marks
                        existing_student.assignment_score = assignment_score
                        existing_student.previous_sem_marks = previous_sem_marks
                        existing_student.class_participation = class_participation
                        existing_student.extracurricular_activity = extracurricular_activity
                        existing_student.final_exam_marks = final_exam_marks
                        
                        # Set result if available
                        if result is not None:
                            existing_student.result = result
                        
                        updated_count += 1
                    else:
                        # Create new record
                        # Create user account for student if not exists
                        user_email = f"{student_id.lower()}@student.edu"
                        existing_user = User.query.filter_by(email=user_email).first()
                        
                        if not existing_user:
                            user = User(
                                email=user_email,
                                full_name=student_name,
                                role='student',
                                student_id=student_id,
                                username=student_id
                            )
                            user.set_password('student123')  # Default password
                            db.session.add(user)
                            db.session.flush()  # Get user ID
                            user_id = user.id
                        else:
                            # Keep account details aligned if this user already exists
                            if not existing_user.student_id:
                                existing_user.student_id = student_id
                            if not existing_user.username:
                                existing_user.username = student_id
                            user_id = existing_user.id
                        
                        student = StudentRecord(
                            user_id=user_id,
                            student_id=student_id,
                            student_name=student_name,
                            gender=gender,
                            age=age,
                            study_hours=study_hours,
                            attendance_percentage=attendance_percentage,
                            internal_marks=internal_marks,
                            assignment_score=assignment_score,
                            previous_sem_marks=previous_sem_marks,
                            class_participation=class_participation,
                            extracurricular_activity=extracurricular_activity,
                            final_exam_marks=final_exam_marks,
                            result=result
                        )
                        db.session.add(student)
                        added_count += 1
                        
                except Exception as row_error:
                    errors.append(f"Row {index + 1}: {str(row_error)}")
            
            db.session.commit()

            if added_count == 0 and updated_count == 0:
                return jsonify({
                    'success': False,
                    'message': 'No rows were imported. Please verify your Excel column names and row values.',
                    'data': {
                        'total_rows': len(df),
                        'added_count': added_count,
                        'updated_count': updated_count,
                        'errors': errors[:20]
                    }
                }), 400
            
            # Clean up uploaded file
            os.remove(filepath)
            
            return jsonify({
                'success': True,
                'message': 'Dataset uploaded successfully',
                'data': {
                    'total_rows': len(df),
                    'added_count': added_count,
                    'updated_count': updated_count,
                    'error_count': len(errors),
                    'errors': errors[:10]  # Limit errors shown
                }
            }), 200
            
        except Exception as process_error:
            # Clean up uploaded file
            if os.path.exists(filepath):
                os.remove(filepath)
            raise process_error
        
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': 'Dataset upload failed',
            'error': str(e)
        }), 500

@faculty_bp.route('/analytics', methods=['GET'])
@faculty_required
def get_analytics_data():
    """Get analytics data for faculty dashboard"""
    try:
        # Get basic statistics
        total_students = StudentRecord.query.count()
        pass_count = StudentRecord.query.filter_by(result='Pass').count()
        fail_count = StudentRecord.query.filter_by(result='Fail').count()
        
        # Get average scores
        avg_internal = db.session.query(db.func.avg(StudentRecord.internal_marks)).scalar() or 0
        avg_assignment = db.session.query(db.func.avg(StudentRecord.assignment_score)).scalar() or 0
        avg_final = db.session.query(db.func.avg(StudentRecord.final_exam_marks)).scalar() or 0
        avg_attendance = db.session.query(db.func.avg(StudentRecord.attendance_percentage)).scalar() or 0
        
        # Get gender distribution
        gender_stats = db.session.query(
            StudentRecord.gender,
            db.func.count(StudentRecord.id)
        ).group_by(StudentRecord.gender).all()
        
        # Get participation statistics
        participation_stats = db.session.query(
            StudentRecord.class_participation,
            db.func.count(StudentRecord.id)
        ).group_by(StudentRecord.class_participation).all()
        
        # Get extracurricular statistics
        activity_stats = db.session.query(
            StudentRecord.extracurricular_activity,
            db.func.count(StudentRecord.id)
        ).group_by(StudentRecord.extracurricular_activity).all()
        
        # Get marks distribution (for charts)
        marks_ranges = [
            ('0-40', StudentRecord.query.filter(StudentRecord.final_exam_marks < 40).count()),
            ('40-60', StudentRecord.query.filter(
                db.and_(StudentRecord.final_exam_marks >= 40, StudentRecord.final_exam_marks < 60)
            ).count()),
            ('60-80', StudentRecord.query.filter(
                db.and_(StudentRecord.final_exam_marks >= 60, StudentRecord.final_exam_marks < 80)
            ).count()),
            ('80-100', StudentRecord.query.filter(StudentRecord.final_exam_marks >= 80).count())
        ]
        
        # Get recent predictions count
        recent_predictions = PredictionLog.query.filter(
            PredictionLog.created_at >= db.func.date('now', '-7 days')
        ).count()
        
        return jsonify({
            'success': True,
            'data': {
                'overview': {
                    'total_students': total_students,
                    'pass_count': pass_count,
                    'fail_count': fail_count,
                    'pass_rate': round((pass_count / total_students * 100), 2) if total_students > 0 else 0,
                    'recent_predictions': recent_predictions
                },
                'averages': {
                    'internal_marks': round(avg_internal, 2),
                    'assignment_score': round(avg_assignment, 2),
                    'final_exam_marks': round(avg_final, 2),
                    'attendance_percentage': round(avg_attendance, 2)
                },
                'distributions': {
                    'gender': dict(gender_stats),
                    'participation': dict(participation_stats),
                    'activities': dict(activity_stats),
                    'marks_ranges': dict(marks_ranges)
                }
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': 'Failed to get analytics data',
            'error': str(e)
        }), 500

@faculty_bp.route('/student/<int:student_id>', methods=['GET'])
@faculty_required
def get_student_details(student_id):
    """Get detailed information about a specific student"""
    try:
        student = StudentRecord.query.get(student_id)
        if not student:
            return jsonify({
                'success': False,
                'message': 'Student not found'
            }), 404
        
        # Get student's prediction history
        predictions = PredictionLog.query.filter_by(
            student_record_id=student_id
        ).order_by(PredictionLog.created_at.desc()).limit(10).all()
        
        return jsonify({
            'success': True,
            'data': {
                'student': student.to_dict(),
                'predictions': [pred.to_dict() for pred in predictions]
            }
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': 'Failed to get student details',
            'error': str(e)
        }), 500

@faculty_bp.route('/register-new-student', methods=['POST'])
@faculty_required
def register_new_student():
    """
    Register a new student (not in dataset) with all their information.
    Faculty can manually enter all student fields here.
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = [
            'student_id', 'student_name', 'gender', 'age', 
            'study_hours', 'attendance_percentage', 'internal_marks',
            'assignment_score', 'previous_sem_marks', 'class_participation',
            'extracurricular_activity', 'final_exam_marks'
        ]
        
        missing_fields = [field for field in required_fields if not data.get(field)]
        if missing_fields:
            return jsonify({
                'success': False,
                'message': 'Missing required fields',
                'missing_fields': missing_fields
            }), 400
        
        student_id = str(data['student_id']).strip()
        student_name = str(data['student_name']).strip()
        
        # Check if student_id already exists
        existing_student = StudentRecord.query.filter_by(student_id=student_id).first()
        if existing_student:
            return jsonify({
                'success': False,
                'message': 'Student with this ID already exists'
            }), 409
        
        # Check if user account already exists
        existing_user = User.query.filter_by(student_id=student_id).first()
        if existing_user:
            return jsonify({
                'success': False,
                'message': 'User account for this student ID already exists'
            }), 409
        
        # Validate numeric fields
        try:
            age = int(data['age'])
            study_hours = int(data['study_hours'])
            attendance_percentage = int(data['attendance_percentage'])
            internal_marks = int(data['internal_marks'])
            assignment_score = int(data['assignment_score'])
            previous_sem_marks = int(data['previous_sem_marks'])
            final_exam_marks = int(data['final_exam_marks'])
            
            # Validate ranges
            if not (1 <= age <= 100):
                return jsonify({'success': False, 'message': 'Age must be between 1 and 100'}), 400
            if study_hours < 0:
                return jsonify({'success': False, 'message': 'Study hours cannot be negative'}), 400
            if not (0 <= attendance_percentage <= 100):
                return jsonify({'success': False, 'message': 'Attendance must be between 0 and 100'}), 400
            if not (0 <= internal_marks <= 100):
                return jsonify({'success': False, 'message': 'Internal marks must be between 0 and 100'}), 400
            if not (0 <= assignment_score <= 100):
                return jsonify({'success': False, 'message': 'Assignment score must be between 0 and 100'}), 400
            if not (0 <= previous_sem_marks <= 100):
                return jsonify({'success': False, 'message': 'Previous semester marks must be between 0 and 100'}), 400
            if not (0 <= final_exam_marks <= 100):
                return jsonify({'success': False, 'message': 'Final exam marks must be between 0 and 100'}), 400
            
        except (ValueError, TypeError):
            return jsonify({
                'success': False,
                'message': 'Numeric fields must be valid numbers'
            }), 400
        
        # Validate gender
        gender = str(data['gender']).strip()
        if gender not in ['Male', 'Female', 'Other']:
            return jsonify({
                'success': False,
                'message': 'Gender must be Male, Female, or Other'
            }), 400
        
        # Validate Yes/No fields
        class_participation = str(data['class_participation']).strip()
        extracurricular_activity = str(data['extracurricular_activity']).strip()
        
        if class_participation not in ['Yes', 'No']:
            return jsonify({
                'success': False,
                'message': 'Class participation must be Yes or No'
            }), 400
        
        if extracurricular_activity not in ['Yes', 'No']:
            return jsonify({
                'success': False,
                'message': 'Extracurricular activity must be Yes or No'
            }), 400
        
        # Optional result field
        result = data.get('result', 'Pass')
        if result not in ['Pass', 'Fail']:
            return jsonify({
                'success': False,
                'message': 'Result must be Pass or Fail'
            }), 400
        
        # Create user account (password = student_id)
        email = f"{student_id.lower()}@student.local"
        user = User(
            email=email,
            username=student_id,
            full_name=student_name,
            student_id=student_id,
            role='student',
            is_active=True,
            is_verified=True
        )
        user.set_password(student_id)  # Password = student_id
        
        db.session.add(user)
        db.session.flush()  # Get user ID
        
        # Create student record
        student = StudentRecord(
            user_id=user.id,
            student_id=student_id,
            student_name=student_name,
            gender=gender,
            age=age,
            study_hours=study_hours,
            attendance_percentage=attendance_percentage,
            internal_marks=internal_marks,
            assignment_score=assignment_score,
            previous_sem_marks=previous_sem_marks,
            class_participation=class_participation,
            extracurricular_activity=extracurricular_activity,
            final_exam_marks=final_exam_marks,
            result=result
        )
        
        db.session.add(student)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'New student registered successfully',
            'data': {
                'user': user.to_dict(),
                'student': student.to_dict(),
                'login_credentials': {
                    'username': student_id,
                    'password': student_id,
                    'note': 'Student can login with their student_id as both username and password'
                }
            }
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': 'Failed to register new student',
            'error': str(e)
        }), 500