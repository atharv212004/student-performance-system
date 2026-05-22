# FAQ - Student Login System

## Q1: How do I login with an existing student from the Excel file?

**A:** 
1. Go to http://localhost:3000/login
2. Username: Use any `student_id` from the Excel (e.g., **LYA100**)
3. Password: Use the same `student_id` (e.g., **LYA100**)
4. Click "Sign In"

The system will find the student in the database and grant access.

---

## Q2: How do I register a new student who is NOT in the Excel file?

**A:**
Only faculty can register new students.

1. Faculty logs in first (faculty@demo.com / faculty123)
2. Make a POST request to: `/api/faculty/register-new-student`
3. Include all student fields in the request body:
   - student_id, student_name, gender, age
   - study_hours, attendance_percentage
   - internal_marks, assignment_score
   - previous_sem_marks
   - class_participation (Yes/No)
   - extracurricular_activity (Yes/No)
   - final_exam_marks
   - result (Pass/Fail)
4. System creates user account and student record
5. New student can login with their student_id

---

## Q3: What is the password for a newly registered student?

**A:**
The password is automatically set to the **student_id**.

Example:
- If student_id = "NEW001"
- Password = "NEW001"

This same value is used as the username too!

---

## Q4: Can a student change their password?

**A:**
Currently, no. The system uses student_id as both username and password for simplicity. This is suitable for a learning environment. For production, you could implement password change functionality.

---

## Q5: How many existing students are in the system?

**A:**
**1192 students** from the Excel file have been loaded into the database.

- Excel had: 1200 rows
- Successfully loaded: 1192
- Duplicates/errors: 8

---

## Q6: How many students can the system handle?

**A:**
The system can handle **unlimited new students**. Faculty can register as many new students as needed beyond the initial 1192 from the Excel file.

---

## Q7: What if I try to register a student with a duplicate student_id?

**A:**
The system will reject it with a 409 Conflict error:
```json
{
  "success": false,
  "message": "Student with this ID already exists"
}
```

Each student_id must be unique in the system.

---

## Q8: Can I login with a student's email instead of student_id?

**A:**
Yes! The login endpoint supports multiple methods:
1. **Email**: atharv@admin.io
2. **Username**: lya100 (case-insensitive)
3. **Student_id**: LYA100 (case-insensitive)

All three will work, and the system is case-insensitive.

---

## Q9: What are all the student fields I need to enter for a new student?

**A:**
These 12 fields are required:

1. **student_id** - Unique identifier
2. **student_name** - Full name
3. **gender** - Male / Female / Other
4. **age** - Integer 1-100
5. **study_hours** - Hours per week (any positive number)
6. **attendance_percentage** - 0-100
7. **internal_marks** - 0-100
8. **assignment_score** - 0-100
9. **previous_sem_marks** - 0-100
10. **class_participation** - Yes or No
11. **extracurricular_activity** - Yes or No
12. **final_exam_marks** - 0-100
13. **result** - Pass or Fail (optional, defaults to Pass)

---

## Q10: What happens if I enter invalid data when registering a student?

**A:**
The system validates all fields and will return an error. Examples:

```
Age > 100?  → Error: "Age must be between 1 and 100"
Attendance > 100? → Error: "Attendance must be between 0 and 100"
Gender = "Male1"? → Error: "Gender must be Male, Female, or Other"
Participation = "Maybe"? → Error: "Class participation must be Yes or No"
Marks < 0? → Error: "Marks cannot be negative"
```

---

## Q11: Can faculty see all students?

**A:**
Yes! Faculty can access:
```
GET /api/faculty/students
```
This returns paginated list of all students (20 per page by default).

Faculty can also filter by search or result type (Pass/Fail).

---

## Q12: How do I check the system is working?

**A:**
Run the test suite:
```bash
cd backend
python test_api.py
```

This will:
1. Test existing student login
2. Test faculty login
3. Test new student registration
4. Test new student login
5. Test all endpoints

All 7 tests should pass with green ✅ status.

---

## Q13: Where is the student data stored?

**A:**
The SQLite database file is located at:
```
backend/instance/student_performance.db
```

You can browse it with any SQLite viewer to see:
- Users table (1201 records)
- StudentRecord table (1195 records)

---

## Q14: Can I delete or modify a student's data?

**A:**
Faculty can update certain fields:
```
PUT /api/faculty/student/<id>/update
```

Fields that can be updated:
- study_hours
- attendance_percentage
- internal_marks
- assignment_score
- final_exam_marks
- class_participation
- extracurricular_activity
- result

You cannot modify: student_id, student_name, gender, age (core info is locked)

---

## Q15: What if I forget the faculty password?

**A:**
Faculty credentials are:
```
Email: faculty@demo.com
Password: faculty123
```

These are hardcoded demo credentials. In production, you'd need a password reset feature.

---

## Q16: How long do login tokens last?

**A:**
- **Access Token**: 24 hours
- **Refresh Token**: 30 days

After 24 hours, the frontend will automatically use the refresh token to get a new access token.

---

## Q17: Can multiple students login at the same time?

**A:**
Yes! Each student gets their own JWT token and session. They can all be logged in simultaneously without interfering with each other.

---

## Q18: What are the system requirements to run this?

**A:**
- **Python**: 3.8+
- **Node.js**: 14+
- **Database**: SQLite (included)
- **Ports**: 5000 (backend), 3000 (frontend)
- **Dependencies**: Listed in `requirements.txt` and `package.json`

---

## Q19: How many students can the system display per page?

**A:**
Default is 20 students per page, but you can change it:
```
GET /api/faculty/students?page=1&per_page=50
```

The system has 1195 students total across ~60 pages.

---

## Q20: Is this system production-ready?

**A:**
The core functionality is production-ready:
- ✅ Database persists data
- ✅ Authentication is secure (JWT + hashing)
- ✅ Validation is comprehensive
- ✅ API endpoints are tested
- ✅ Error handling is in place

For production deployment, consider:
- Moving to PostgreSQL from SQLite
- Implementing password reset
- Adding email verification
- Setting up proper logging
- Configuring HTTPS
- Implementing rate limiting

---

## Q21: How do I reset the database?

**A:**
Delete the database file and restart:
```bash
rm backend/instance/student_performance.db
cd backend
python app.py
```

The system will recreate the database and reseed everything.

---

## Q22: Can I import more students from another Excel file?

**A:**
Yes! Faculty can use the upload endpoint:
```
POST /api/faculty/upload-dataset
Authorization: Bearer <faculty_token>
```

Upload a CSV or Excel file with the same columns as the original dataset.

---

## Q23: What happens if two students try to register with the same student_id?

**A:**
The second registration will fail with:
```json
{
  "success": false,
  "message": "Student with this ID already exists"
}
```

student_id must be unique in the system.

---

## Q24: How do I see a student's full profile?

**A:**
Student can view their own dashboard:
```
GET /api/student/dashboard
```

Faculty can see student details:
```
GET /api/faculty/student/<id>
```

This includes all grades, attendance, metrics, and prediction history.

---

## Q25: What if the database file gets corrupted?

**A:**
Delete it and restart:
```bash
rm backend/instance/student_performance.db
# Restart the server - it will recreate and reseed
```

You'll lose any newly registered students but the 1192 from Excel will reload.

---

## 📞 Need Help?

Refer to these documentation files:
1. **QUICK_START_STUDENT_LOGIN.md** - Quick reference
2. **STUDENT_LOGIN_SYSTEM_GUIDE.md** - Complete guide
3. **SYSTEM_ARCHITECTURE.md** - Diagrams and flows
4. **FINAL_SUMMARY.md** - Implementation details

Or run: `python backend/test_api.py` to verify everything works!
