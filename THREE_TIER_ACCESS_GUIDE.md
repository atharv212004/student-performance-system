# Three-Tier Access System - Complete Setup Guide

## Overview

Your Student Performance System has three user roles with distinct permissions:

1. **Student** - View personal performance analytics and graphs
2. **Faculty** - Monitor all students, upload/manage data, view analytics
3. **Admin** - System-wide management, user management, model training

---

## 📊 System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                  Student Performance System                  │
├─────────────────────────────────────────────────────────────┤
│                     Authentication                           │
│         (JWT-based with role-based access control)          │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  ADMIN              FACULTY             STUDENT             │
│  ├─ Users           ├─ Students        ├─ Dashboard        │
│  ├─ System          ├─ Upload Data     ├─ Performance      │
│  ├─ Insights        ├─ Analytics       ├─ Predictions      │
│  └─ Train Models    └─ Predictions     └─ Reports          │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## 🚀 Quick Start (5 Steps)

### Step 1: Install Dependencies

```bash
# Backend
cd backend
pip install -r requirements.txt

# Frontend
cd ../frontend
npm install
```

### Step 2: Initialize Database

```bash
cd backend
python -c "from app import create_app; from models.db_models import init_db; app = create_app(); init_db(app)"
```

### Step 3: Load Dataset

```bash
cd backend
python -c "
from app import create_app
from models.db_models import db, User, StudentRecord
from ml.data_preprocessing import DataPreprocessor
import pandas as pd

app = create_app()
with app.app_context():
    # Load dataset
    df = pd.read_excel('data/clean_student_dataset.xlsx')
    
    # Get or create faculty user for data creation
    faculty = User.query.filter_by(email='faculty@demo.com').first()
    
    for _, row in df.iterrows():
        student_record = StudentRecord(
            user_id=faculty.id,  # Associate with faculty
            student_id=str(row['student_id']),
            student_name=row['student_name'],
            gender=row['gender'],
            age=int(row['age']),
            study_hours=int(row['study_hours']),
            attendance_percentage=int(row['attendance_percentage']),
            internal_marks=int(row['internal_marks']),
            assignment_score=int(row['assignment_score']),
            previous_sem_marks=int(row['previous_sem_marks']),
            class_participation=row['class_participation'],
            extracurricular_activity=row['extracurricular_activity'],
            final_exam_marks=int(row['final_exam_marks']),
            result=row['result']
        )
        db.session.add(student_record)
    
    db.session.commit()
    print(f'✅ Loaded {len(df)} student records')
"
```

### Step 4: Train ML Models

```bash
cd backend
python ml/train_model.py
```

### Step 5: Start the Application

```bash
# Terminal 1: Backend
cd backend
python app.py

# Terminal 2: Frontend
cd frontend
npm run dev
```

---

## 👤 Role Specifications

### STUDENT ACCESS

#### Routes
- `/student/dashboard` - Overview with metrics
- `/student/performance` - Detailed analytics
- `/student/predictions` - AI predictions
- `/student/report/download` - PDF reports
- `/student/progress/track` - Progress tracking

#### Student can see:
✅ Personal performance metrics
✅ Marks breakdown (internal, assignment, final exam)
✅ Performance trends (line charts)
✅ Study patterns analysis
✅ Risk assessment and predictions
✅ Download performance reports
✅ Attendance and participation scores

#### Available Graphs:
- **Line Chart**: Performance trends over time
- **Bar Chart**: Marks breakdown by assessment type
- **Performance Pie Chart**: Score distribution
- **Study efficiency metrics**: Hours vs. performance

#### Sample Student Login:
```
Email: john@student.io
Password: john@student.io
Role: student
```

---

### 👨‍🏫 FACULTY ACCESS

#### Routes
- `/faculty/dashboard` - Analytics overview
- `/faculty/students` - List all students
- `/faculty/student/<id>` - Student details
- `/faculty/student/<id>/update` - Update marks
- `/faculty/upload-dataset` - Upload CSV/Excel
- `/faculty/analytics` - Comprehensive analytics

#### Faculty can see:
✅ All student records and performance
✅ Class-wide analytics and trends
✅ Gender distribution
✅ Participation statistics
✅ Performance distribution graphs
✅ Upload and manage datasets
✅ Update student marks
✅ Recent prediction history

#### Available Analytics:
- Total students and pass rate
- Average scores by assessment
- Performance distributions (0-40, 40-60, 60-80, 80-100)
- Gender-wise analysis
- Participation vs. performance
- Extracurricular involvement impact

#### Sample Faculty Login:
```
Email: faculty@demo.com
Password: faculty123
Role: faculty
```

---

### 🔐 ADMIN ACCESS

#### Routes
- `/admin/dashboard` - System overview
- `/admin/users` - User management
- `/admin/system-insights` - System statistics
- `/admin/predictions/logs` - Prediction logs
- `/admin/user/<id>` - Edit user
- `/admin/train-model` - Trigger model training

#### Admin can see:
✅ System-wide statistics
✅ User management and verification
✅ Student records overview
✅ Model training status
✅ Prediction usage statistics
✅ Risk distribution analysis
✅ All prediction logs
✅ System health metrics

#### Admin Capabilities:
- ✅ Create/edit/delete users
- ✅ Verify faculty accounts
- ✅ Train ML models
- ✅ View all predictions
- ✅ System configuration
- ✅ Database insights

#### Sample Admin Login:
```
Email: Atharv Pai / atharv@admin.io
Password: 123456
Role: admin
```

---

## 📈 Student Performance Analytics

### Data Used
Dataset: `clean_student_dataset.xlsx`

Columns available for analysis:
- `student_id` - Unique identifier
- `student_name` - Full name
- `gender` - Gender
- `age` - Age
- `study_hours` - Weekly study hours
- `attendance_percentage` - Attendance %
- `internal_marks` - Internal exam marks (0-100)
- `assignment_score` - Assignment marks (0-100)
- `previous_sem_marks` - Previous semester marks
- `class_participation` - Yes/No
- `extracurricular_activity` - Yes/No
- `final_exam_marks` - Final exam marks (0-100)
- `result` - Pass/Fail

### Calculated Metrics
Each student sees:

1. **Overall GPA** = Average of (internal, assignment, final)
2. **Performance Trends** = Historical performance data
3. **Study Patterns** = Daily study hours, participation score, activity involvement
4. **Risk Assessment** = Low/Medium/High based on ML prediction
5. **Performance Rating** = Based on marks and attendance

### Individual Student Analysis

When a student logs in to `/student/performance`:

```json
{
  "marks_breakdown": {
    "internal_marks": 80,
    "assignment_score": 82,
    "final_exam_marks": 81,
    "previous_sem_marks": 78
  },
  "performance_trends": {
    "months": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "scores": [78, 83, 80, 82, 81, 81]
  },
  "study_patterns": {
    "daily_hours": 4.3,
    "attendance_pattern": 85,
    "participation_score": 85,
    "activity_involvement": 90
  },
  "overall_gpa": 8.05
}
```

---

## 🔐 Access Control Implementation

### Backend Protection

```python
# Student Access
@student_required  # Enforces role == 'student'
def student_endpoint():
    user_id = get_jwt_identity()
    student = StudentRecord.query.filter_by(user_id=user_id).first()
    # Returns only this student's data
    
# Faculty Access  
@faculty_required  # Enforces role in ['faculty', 'admin']
def faculty_endpoint():
    # Can access all students
    students = StudentRecord.query.all()
    
# Admin Access
@admin_required  # Enforces role == 'admin'
def admin_endpoint():
    # Full system access
```

### Frontend Protection

```jsx
// ProtectedRoute.jsx - Route guard component
<ProtectedRoute 
  requiredRole="student"
  redirectTo="/login"
>
  <StudentDashboard />
</ProtectedRoute>
```

---

## 🧪 Verification Script

Run this to verify the complete system:

```bash
cd backend
python test_complete_system.py
```

Expected output:
```
🚀 COMPLETE SYSTEM TEST
============================================================
1. Testing Database and Models...
   ✅ Demo users exist
   📊 Users: 3, Student Records: 100

2. Testing ML System...
   ✅ ML model available
   🤖 Prediction: Pass (92.45%)
   🎯 Risk Level: Low
   ✅ ML prediction working

3. Testing API Endpoints...
   ✅ Health endpoint working
   ✅ Login endpoint working
   ✅ Dashboard endpoint working
   ✅ Performance analytics working
```

---

## 📊 Testing Different Roles

### Test Student Access

```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@student.io",
    "password": "john@student.io"
  }'

# Get student token, then:
curl -X GET http://localhost:5000/api/student/dashboard \
  -H "Authorization: Bearer <TOKEN>"
```

### Test Faculty Access

```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "faculty@demo.com",
    "password": "faculty123"
  }'

# Get faculty token, then:
curl -X GET http://localhost:5000/api/faculty/students \
  -H "Authorization: Bearer <TOKEN>"
```

### Test Admin Access

```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "atharv@admin.io",
    "password": "123456"
  }'

# Get admin token, then:
curl -X GET http://localhost:5000/api/admin/system-insights \
  -H "Authorization: Bearer <TOKEN>"
```

---

## 📱 Available Graphs for Students

### 1. Performance Line Chart
Shows score trends over months
- Data: Performance scores
- X-axis: Months
- Y-axis: Scores

### 2. Marks Breakdown Bar Chart
Shows different assessment types
- Internal Marks
- Assignment Score
- Previous Sem Marks
- Final Exam Marks

### 3. Study Efficiency Metrics
Shows correlation between hours and results
- Study hours
- Performance score
- Participation level

### 4. Gender-wise Distribution (Faculty view)
Pie/Bar chart of gender distribution

### 5. Marks Distribution (Faculty view)
Shows: 0-40, 40-60, 60-80, 80-100 ranges

---

## 🛠️ Troubleshooting

### Issue: "Student record not found"
**Solution**: 
- Ensure dataset is loaded (Step 3)
- Create user account for student first
- Faculty must add student record via upload

### Issue: ML Model Not Available
**Solution**:
```bash
cd backend
python ml/train_model.py
```

### Issue: Cannot Login
**Solution**:
- Use correct credentials from demo accounts above
- Ensure database is initialized
- Check if user exists: `python -c "from models.db_models import User; print(User.query.all())"`

### Issue: CORS Errors
**Solution**: Ensure frontend is running on correct port:
```bash
cd frontend
npm run dev  # Runs on http://localhost:5173 by default
```

---

## 📚 API Documentation

See [API_DOCUMENTATION.md](./backend/API_DOCUMENTATION.md) for complete endpoint specifications.

## 🔗 Related Documentation

- [QUICK_START_GUIDE.md](./QUICK_START_GUIDE.md)
- [SETUP_INSTRUCTIONS.md](./SETUP_INSTRUCTIONS.md)
- [API_ROUTES_SUMMARY.md](./backend/API_ROUTES_SUMMARY.md)
- [ML Models README](./backend/ml/README.md)

---

## ✅ Verification Checklist

- [ ] Backend running on http://localhost:5000
- [ ] Frontend running on http://localhost:5173
- [ ] Can login as Student
- [ ] Student sees personal performance graphs
- [ ] Can login as Faculty
- [ ] Faculty sees all student analytics
- [ ] Can login as Admin
- [ ] Admin sees system insights
- [ ] ML models trained successfully
- [ ] Student can download performance report
- [ ] Faculty can upload dataset
- [ ] Role-based access control working

---

## 🎓 System Features Summary

| Feature | Student | Faculty | Admin |
|---------|---------|---------|-------|
| View Personal Data | ✅ | ❌ | ✅ |
| View All Students | ❌ | ✅ | ✅ |
| Update Marks | ❌ | ✅ | ✅ |
| Upload Dataset | ❌ | ✅ | ✅ |
| View Analytics | ✅ | ✅ | ✅ |
| Manage Users | ❌ | ❌ | ✅ |
| Train Models | ❌ | ❌ | ✅ |
| View Predictions | ✅ | ✅ | ✅ |
| Download Reports | ✅ | ❌ | ✅ |

---

## 📞 Support

For issues or questions, refer to:
1. [README.md](./README.md) - Project overview
2. [API_DOCUMENTATION.md](./backend/API_DOCUMENTATION.md) - API reference
3. Test scripts: `backend/test_*.py`

Enjoy your Student Performance System! 🎉
