# 🚀 START YOUR SYSTEM - STEP BY STEP

## What Was Fixed

```
❌ BEFORE: Infinite reload loop, CORS errors, 401 on refresh
✅ AFTER:  Everything working, proper authentication, smooth login
```

---

## 🎯 STEP 1: Start Backend

### Open PowerShell/Terminal

```powershell
cd e:\Project\student-performance-system\backend
python app.py
```

### You should see:

```
WARNING in app.run_simple
  * Serving Flask app 'app'
  * Debug mode: on
  * Running on http://127.0.0.1:5000
  * Press CTRL+C to quit
  * Restarting with stat reloader
```

✅ **Backend is ready when you see "Running on http://127.0.0.1:5000"**

---

## 🎯 STEP 2: Start Frontend (NEW Terminal)

### Open another PowerShell/Terminal

```powershell
cd e:\Project\student-performance-system\frontend
npm run dev
```

### You should see:

```
VITE v5.0.0 ready in 150 ms

➜  Local:   http://localhost:5173/
➜  press h + enter to show help
```

✅ **Frontend is ready when you see "Local: http://localhost:5173/"**

---

## 🎯 STEP 3: Open in Browser

Navigate to: **http://localhost:5173**

You should see the login page.

---

## 🎯 STEP 4: Login

Choose one of these:

### Option A: Login as Admin
```
Email:    admin@demo.com
Password: admin123
```
**You'll see**: System Insights, User Management

### Option B: Login as Faculty
```
Email:    faculty@demo.com
Password: faculty123
```
**You'll see**: Student List, Analytics Dashboard

### Option C: Login as Student
```
Email:    john@student.io
Password: john@student.io
```
**You'll see**: Personal Dashboard with graphs

---

## ✅ Verification

After login, check these:

```
✅ Page loads (no infinite reload)
✅ Dashboard displays (no 401 errors)
✅ No CORS warnings in console (F12)
✅ Sidebar appears
✅ Able to navigate
```

---

## 🐛 Troubleshooting

### Problem: "Connection refused" or "Cannot reach server"

**Solution**:
```powershell
# Check backend is running
# Backend terminal should show: "Running on http://127.0.0.1:5000"

# If not, restart backend:
# 1. Stop it: Ctrl+C
# 2. Wait 2 seconds
# 3. Run: python app.py
```

### Problem: "Page keeps reloading"

**Solution**:
```javascript
// Open DevTools: F12
// Go to Console tab
// Run this command:
localStorage.clear()
sessionStorage.clear()

// Then refresh page: F5
```

### Problem: "CORS error" in console

**Solution**:
- Make sure CORS fix is applied: `backend/config.py` has 5173 in CORS_ORIGINS
- Restart backend completely (Ctrl+C, then python app.py)
- Restart frontend (Ctrl+C in frontend terminal, then npm run dev)

### Problem: "Cannot find module" error

**Solution**:
```powershell
cd frontend
npm install
npm run dev
```

---

## 📊 Server Status Check

### Backend Health Check

Open new terminal:
```powershell
curl http://localhost:5000/api/health
```

Should return:
```json
{
  "success": true,
  "message": "Student Performance Analytics API is running",
  "version": "1.0.0"
}
```

### Frontend Status

Visit in browser: http://localhost:5173

Should show login page

---

## 🎓 After Successful Login

### You can now:

#### As Student (john@student.io):
- View dashboard with personal metrics
- See performance graphs (bar chart, line chart, etc.)
- Check AI predictions
- Download personal report

#### As Faculty (faculty@demo.com):
- View all students
- See class analytics
- Update student marks
- Upload datasets
- View predictions

#### As Admin (admin@demo.com):
- View all users
- Manage user accounts
- See system statistics
- Train ML models

---

## 📝 What Each Window Should Show

### Backend Terminal
```
[Backend running]
http://127.0.0.1:5000
[Shows API requests]
POST /api/auth/login 200 OK
GET /api/student/dashboard 200 OK
```

### Frontend Terminal
```
[Frontend running]
Local: http://localhost:5173/
[Hot reload active]
```

### Browser
```
[Login page or Dashboard]
[Charts and graphs]
[No errors in F12 console]
```

---

## ✨ System is Working When:

1. ✅ You can login without page reload
2. ✅ Dashboard appears after login
3. ✅ No red/orange errors in console
4. ✅ Browser shows http://localhost:5173/student/dashboard (or similar)
5. ✅ Charts/graphs render properly
6. ✅ Clicking buttons works

---

## 🛑 To Stop the System

### Stop Backend:
In backend terminal: **Ctrl+C**

### Stop Frontend:
In frontend terminal: **Ctrl+C**

---

## 🔄 To Restart:

Just run the same commands again in their terminals:

```powershell
# Terminal 1 - Backend
cd e:\Project\student-performance-system\backend
python app.py

# Terminal 2 - Frontend
cd e:\Project\student-performance-system\frontend
npm run dev
```

---

## 💾 Database & Data

### Database location: 
`e:\Project\student-performance-system\backend\student_performance.db`

### To load sample data (optional):
```powershell
cd backend
python load_dataset.py
```

### To train ML models (optional):
```powershell
cd backend
python ml/train_model.py
```

---

## 📞 Quick Reference

| What | Command | Port |
|------|---------|------|
| Start Backend | `python app.py` | 5000 |
| Start Frontend | `npm run dev` | 5173 |
| Backend API | http://localhost:5000 | 5000 |
| Frontend App | http://localhost:5173 | 5173 |
| Health Check | http://localhost:5000/api/health | 5000 |

---

## 🎉 You're Ready!

Follow these steps and your system will be up and running with:
- ✅ Proper authentication
- ✅ Three-tier access control
- ✅ No infinite reload loops
- ✅ Student performance analytics
- ✅ AI predictions
- ✅ Report generation

**Let's go! 🚀**
