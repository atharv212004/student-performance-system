# 🚀 QUICK START - Connection Issues FIXED

## ✅ Issues Resolved

1. **CORS Error** - Frontend couldn't reach backend (port mismatch)
2. **Token Refresh Loop** - Browser kept refreshing due to 401 errors
3. **Database Not Found** - Demo users not initialized
4. **Wrong API Base URL** - Frontend using relative URL with different port

---

## 🔧 What Was Fixed

### Backend (config.py)
✅ Updated CORS to accept requests from:
- localhost:5173 (Vite frontend)
- localhost:5174 (alternate)
- 127.0.0.1:5173, 5174

### Frontend (api.js)  
✅ Changed API base URL from `/api` to `http://localhost:5000/api`

### Database (init_db.py)
✅ Created and initialized database with demo users

---

## 🚀 STARTUP - DO THIS NOW

### Step 1: Open Terminal 1 (Backend)

```powershell
cd e:\Project\student-performance-system\backend
python app.py
```

**Expected output:**
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### Step 2: Open Terminal 2 (Frontend)

```powershell
cd e:\Project\student-performance-system\frontend
npm run dev
```

**Expected output:**
```
VITE v4.x.x  ready in xxx ms

➜  Local:   http://localhost:5173/
```

### Step 3: Open Browser

Navigate to: **http://localhost:5173**

---

## 🔐 Login & Test

### ✅ Test as ADMIN
```
Email:    admin@demo.com
Password: admin123
```
**You should see**: System Insights, User Management, Model Training

### ✅ Test as FACULTY  
```
Email:    faculty@demo.com
Password: faculty123
```
**You should see**: Student List, Analytics, Upload Dataset

### ✅ Test as STUDENT
```
Email:    john@student.io
Password: john@student.io
```
**You should see**: Personal Dashboard, Performance Graphs, Predictions

---

## ✅ Verification Checklist

After starting both servers, check:

- [ ] Backend running on http://localhost:5000
- [ ] Frontend running on http://localhost:5173
- [ ] Can login without page reload loop
- [ ] Dashboard loads without 401 errors
- [ ] Charts render properly
- [ ] No CORS errors in browser console

---

## 🐛 If You Still Have Issues

### Issue 1: "CORS error" or "blocked by CORS policy"
**Solution:**
```powershell
# Restart both terminals completely
# Backend: Stop with Ctrl+C
# Frontend: Stop with Ctrl+C

# Clear any cache
# Browser: Ctrl+Shift+Delete (Clear Browsing Data)
# Make sure to check "Cookies and other site data"

# Restart backend
cd backend
python app.py

# Restart frontend (in new terminal)
cd frontend
npm run dev
```

### Issue 2: "Cannot GET /login"
**Solution:**
- Make sure frontend is running on http://localhost:5173
- Check the terminal shows "Local: http://localhost:5173"
- Try http://localhost:5173/login directly

### Issue 3: Page keeps reloading
**Solution:**
```javascript
// Open browser DevTools (F12)
// Go to Console tab
// Clear browser storage:
localStorage.clear()
sessionStorage.clear()

// Refresh page (F5)
```

### Issue 4: Backend won't start ("Address already in use")
**Solution:**
```powershell
# Find and kill process using port 5000
Get-Process | Where-Object {$_.Name -match "python"} | Stop-Process -Force

# Or specify different port:
$env:FLASK_PORT=5001
python app.py
```

### Issue 5: Frontend won't start (npm error)
**Solution:**
```powershell
# Reinstall dependencies
cd frontend
npm install

# Clear npm cache
npm cache clean --force

# Try again
npm run dev
```

---

## 📊 Next Steps

### After successful login:

1. **Load Sample Data**
   ```powershell
   cd backend
   python load_dataset.py
   ```
   This loads 100+ students from clean_student_dataset.xlsx

2. **Train ML Models**
   ```powershell
   cd backend
   python ml/train_model.py
   ```
   Trains ensemble model for predictions

3. **Upload Your Own Dataset**
   - Login as Faculty
   - Go to "Upload Dataset"
   - Select your CSV/Excel file
   - Upload and review

---

## 🎯 What Each Role Can Do

### 👨‍💼 ADMIN (admin@demo.com)
- ✅ View all users
- ✅ Manage user accounts
- ✅ Train ML models
- ✅ View system statistics
- ✅ See all predictions

### 👨‍🏫 FACULTY (faculty@demo.com)  
- ✅ View all student records
- ✅ Update student marks
- ✅ Upload datasets
- ✅ View class analytics
- ✅ Download reports

### 🎓 STUDENT (john@student.io)
- ✅ View personal dashboard
- ✅ See performance graphs
- ✅ View AI predictions
- ✅ Download personal report
- ✅ Check study progress

---

## 📱 Available Graphs (Student View)

When logged in as student, go to Performance to see:

1. **Marks Breakdown** - Bar chart of all assessment types
2. **Performance Trends** - Line chart showing progress
3. **Study Patterns** - Metrics for study efficiency
4. **GPA Overview** - Overall score card

---

## 🎨 API Endpoints

### Authentication
- `POST /api/auth/login` - Login
- `POST /api/auth/register` - Register
- `POST /api/auth/refresh` - Refresh token
- `POST /api/auth/logout` - Logout

### Student
- `GET /api/student/dashboard` - Dashboard data
- `GET /api/student/performance` - Analytics
- `POST /api/student/predict` - AI prediction
- `GET /api/student/report/download` - Download report

### Faculty
- `GET /api/faculty/students` - All students
- `GET /api/faculty/analytics` - Class analytics
- `PUT /api/faculty/student/<id>/update` - Update marks
- `POST /api/faculty/upload-dataset` - Upload data

### Admin
- `GET /api/admin/users` - All users
- `GET /api/admin/system-insights` - System stats
- `GET /api/admin/predictions/logs` - All predictions

---

## 💡 Pro Tips

1. **Check Network Tab**: If you see 401 errors on refresh endpoint, tokens might be expiring too quickly
2. **Check Console**: Browser F12 → Console shows actual error messages
3. **Check Backend Logs**: Backend terminal shows API requests and errors
4. **Database Location**: `backend/student_performance.db` (SQLite)
5. **Model Location**: `backend/ml/saved/` (trained models)

---

## 📞 Still Having Issues?

1. Check the comprehensive guide: `THREE_TIER_ACCESS_GUIDE.md`
2. Check API docs: `backend/API_DOCUMENTATION.md`
3. Run test script: `python backend/test_complete_system.py`

---

## ✨ System Ready!

Once both servers are running on their correct ports, your system is ready to use:
- **Backend**: http://localhost:5000 ✅
- **Frontend**: http://localhost:5173 ✅
- **Database**: SQLite initialized ✅
- **CORS**: Properly configured ✅
- **Tokens**: JWT working ✅

**Happy Learning!** 🎓
