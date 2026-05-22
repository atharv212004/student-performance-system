# Student Individual Analysis Graphs - Complete Reference

## Overview

Each student accessing their dashboard sees **individual analysis graphs** tailored to their performance data from the `clean_student_dataset`.

---

## Student Dashboard Components

### 1. Main Dashboard (`/student/dashboard`)

**Data Shown**: Student's personal metrics

```javascript
{
  student_info: {
    student_id: "STU001",
    student_name: "John Doe",
    gender: "Male",
    age: 20,
    study_hours: 28,        // Per week
    attendance_percentage: 85,
    internal_marks: 80,
    assignment_score: 82,
    previous_sem_marks: 78,
    class_participation: "Yes",
    extracurricular_activity: "Yes",
    final_exam_marks: 81,
    result: "Pass"
  },
  
  performance_metrics: {
    overall_score: 81,        // Average of all marks
    attendance_rate: 85,
    study_hours_per_week: 28,
    participation_level: "Yes",
    extracurricular_involvement: "Yes"
  },
  
  latest_prediction: {
    prediction_result: "Pass",
    prediction_probability: 92.45,   // Confidence
    risk_level: "Low"
  },
  
  prediction_history: [
    // Last 5 predictions...
  ]
}
```

---

### 2. Performance Analytics Page (`/student/performance`)

**Route**: `GET /api/student/performance`

**Graphs Displayed**:

#### Graph 1: **Marks Breakdown (Bar Chart)**
- **Component**: `BarChart` with marks data
- **Data Points**:
  - Internal Marks: 80
  - Assignment Score: 82
  - Final Exam Marks: 81
  - Previous Sem Marks: 78
- **Visualization**: Horizontal or vertical bar chart
- **Colors**: Blue, Green, Orange, Red
- **Shows**: Comparison of different assessment types

```javascript
// BarChart Props
{
  title: "Marks Breakdown",
  data: {
    labels: ["Internal", "Assignment", "Final Exam", "Previous Sem"],
    datasets: [{
      label: "Marks",
      data: [80, 82, 81, 78]
    }]
  },
  height: 300
}
```

---

#### Graph 2: **Performance Trends (Line Chart)**
- **Component**: `LineChart`
- **Data Points**: 6 months of performance
- **Calculation**:
  ```
  Month 1: previous_sem_marks = 78
  Month 2: previous_sem_marks + 5 = 83
  Month 3: internal_marks = 80
  Month 4: assignment_score = 82
  Month 5: final_exam_marks = 81
  Month 6: average = 81
  ```
- **Visualization**: Line graph with trend
- **Shows**: Improvement or decline over time

```javascript
// LineChart Props
{
  title: "Performance Trends",
  data: {
    labels: ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    datasets: [{
      label: "Score",
      data: [78, 83, 80, 82, 81, 81],
      borderColor: "#3B82F6"
    }]
  }
}
```

---

#### Graph 3: **Study Patterns Analysis**
- **Component**: Custom metrics display
- **Data Points**:
  ```
  Daily Study Hours = study_hours / 7 = 28/7 = 4 hours/day
  Attendance Pattern = attendance_percentage = 85%
  Participation Score = 85 if class_participation == "Yes" else 45 = 85
  Activity Involvement = 90 if extracurricular_activity == "Yes" else 30 = 90
  ```
- **Display**: Cards or gauge charts
- **Shows**: Balance between study and other activities

---

#### Graph 4: **Overall GPA Card**
- **Calculation**:
  ```
  GPA = (internal_marks + assignment_score + final_exam_marks + previous_sem_marks) / 4 / 10
     = (80 + 82 + 81 + 78) / 4 / 10
     = 321 / 4 / 10
     = 8.025
  ```
- **Display**: Large prominent card
- **Shows**: Overall academic performance at a glance

---

### 3. Predictions Page (`/student/predictions`)

**Route**: `GET /api/student/predict`

**Displays**:
- ML Model Prediction (Pass/Fail)
- Confidence Score (0-100%)
- Risk Level Assessment (Low/Medium/High)
- Personalized Feedback

```javascript
{
  prediction_result: "Pass",
  prediction_probability: 92.45,
  risk_level: "Low",
  feedback: "Great performance! Keep up the excellent work...",
  model_used: "Ensemble (RF + GB + SVM)"
}
```

---

### 4. Predictions History (`/student/predictions/history`)

**Route**: `GET /api/student/predictions/history`

**Displays**: Paginated list of all student's past predictions
```javascript
[
  {
    prediction_result: "Pass",
    prediction_probability: 92.45,
    risk_level: "Low",
    created_at: "2024-05-01T10:30:00"
  },
  {
    prediction_result: "Pass",
    prediction_probability: 88.20,
    risk_level: "Low",
    created_at: "2024-04-28T14:15:00"
  }
  // ... more predictions
]
```

---

### 5. Reports Page (`/student/reports`)

**Route**: `GET /api/student/report/download`

**Downloads**: PDF report containing:
- Student information
- Performance metrics
- All graphs
- Latest prediction
- Recommendations

---

## Available Chart Components

### Chart 1: BarChart

```jsx
<BarChart 
  data={{
    labels: ["Category 1", "Category 2", "Category 3"],
    datasets: [{
      label: "Score",
      data: [80, 82, 81]
    }]
  }}
  title="Performance Comparison"
  height={300}
  showLegend={true}
/>
```

**Use Cases**:
- Marks breakdown by assessment type
- Comparison with class averages
- Gender-wise distribution (Faculty)
- Study hours vs performance

---

### Chart 2: LineChart

```jsx
<LineChart 
  data={{
    labels: ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    datasets: [{
      label: "Performance",
      data: [78, 80, 82, 81, 83, 81]
    }]
  }}
  title="Performance Trends"
  height={300}
/>
```

**Use Cases**:
- Performance over time
- Attendance trend
- Study hours trend
- Grade progression

---

### Chart 3: PieChart

```jsx
<PieChart 
  data={{
    labels: ["Male", "Female"],
    datasets: [{
      data: [45, 55]
    }]
  }}
  title="Gender Distribution"
/>
```

**Use Cases**:
- Gender distribution
- Pass/Fail ratio
- Result distribution
- Participation breakdown

---

### Chart 4: ScatterChart

```jsx
<ScatterChart 
  data={{
    datasets: [{
      label: "Study Hours vs Marks",
      data: [
        {x: 20, y: 75},
        {x: 28, y: 81},
        {x: 35, y: 88}
      ]
    }]
  }}
  title="Correlation Analysis"
/>
```

**Use Cases**:
- Study hours vs final marks
- Attendance vs performance
- Internal marks vs final exam
- Age vs performance

---

## Data Flow for Student Analytics

```
┌─────────────────────────────────────┐
│  clean_student_dataset.xlsx         │
│  (Row with student data)            │
└──────────────┬──────────────────────┘
               │
               ▼
┌──────────────────────────────────────┐
│  Database: StudentRecord Table       │
│  (Persistent storage)                │
└──────────────┬──────────────────────┘
               │
               ▼
┌──────────────────────────────────────┐
│  Backend API: /student/performance   │
│  (Calculate metrics & trends)        │
└──────────────┬──────────────────────┘
               │
               ▼
┌──────────────────────────────────────┐
│  Frontend: StudentPerformance.jsx    │
│  (Render charts & components)        │
└──────────────┬──────────────────────┘
               │
               ▼
┌──────────────────────────────────────┐
│  Student sees:                       │
│  - Marks breakdown chart             │
│  - Performance trends                │
│  - Study patterns                    │
│  - GPA score                         │
└──────────────────────────────────────┘
```

---

## Example Student Data Flow

### Dataset Row
```
student_id      STU001
student_name    John Doe
gender          Male
age             20
study_hours     28
attendance      85
internal_marks  80
assignment      82
prev_sem        78
participation   Yes
activity        Yes
final_exam      81
result          Pass
```

### What Student Sees - Dashboard
```
Name: John Doe
ID: STU001
Overall Score: 81/100
Pass Rate: 100%
Study Hours: 28/week
```

### What Student Sees - Performance
```
MARKS BREAKDOWN
Internal:      80 ████████
Assignment:    82 ████████░
Final Exam:    81 ████████
Previous:      78 ███████░

PERFORMANCE TREND
[Line chart showing upward trend]

STUDY PATTERNS
Daily: 4 hours
Attendance: 85%
Participation: Excellent (85/100)

GPA: 8.03
```

### What Student Sees - Predictions
```
AI PREDICTION: PASS ✅
Confidence: 92.45%
Risk Level: LOW 🟢

Feedback: "Excellent performance! Your consistent 
study habits and high participation are paying off. 
Keep maintaining your attendance and study routine."
```

---

## Accessing Student Dashboard

### Step 1: Login
```
URL: http://localhost:5173/login
Email: john@student.io
Password: john@student.io
```

### Step 2: Navigate to Performance
```
URL: http://localhost:5173/student/performance
Shows: Individual performance analytics
```

### Step 3: View Predictions
```
URL: http://localhost:5173/student/predictions
Shows: AI predictions with confidence scores
```

### Step 4: Download Report
```
Button: "Download Report"
Format: PDF
Contains: All analytics and predictions
```

---

## Customizing Student Analytics

### To Add New Graph:

1. **Create new chart data endpoint** in `backend/routes/student_routes.py`:
```python
@student_bp.route('/analytics/custom', methods=['GET'])
@student_required
def get_custom_analytics():
    user_id = int(get_jwt_identity())
    student = StudentRecord.query.filter_by(user_id=user_id).first()
    
    return jsonify({
        'success': True,
        'data': {
            'your_metric': calculate_metric(student)
        }
    })
```

2. **Add API call** in `frontend/src/services/api.js`:
```javascript
getCustomAnalytics: async () => {
  const response = await api.get('/student/analytics/custom');
  return response.data.data;
}
```

3. **Create component** in `frontend/src/pages/student/StudentPerformance.jsx`:
```jsx
const CustomChart = ({ data }) => (
  <LineChart data={data} title="Custom Analytics" />
);
```

---

## Performance Metrics Calculations

### GPA Calculation
```
GPA = Average(internal_marks, assignment_score, final_exam_marks, previous_sem_marks) / 10
```

### Performance Index (Advanced)
```
Performance_Index = 
  0.3 × internal_marks + 
  0.2 × assignment_score + 
  0.4 × final_exam_marks + 
  0.1 × previous_sem_marks
```

### Study Efficiency
```
Study_Efficiency = final_exam_marks / (study_hours + 1)
```

### Risk Assessment
```
Risk_Level = 
  - Low: if probability > 85%
  - Medium: if 70% < probability < 85%
  - High: if probability < 70%
```

---

## Summary

Students can see:

✅ **Personal Dashboard**
- Overall score
- Key metrics
- Recent predictions

✅ **Performance Analytics**
- Marks breakdown (bar chart)
- Performance trends (line chart)
- Study patterns (metrics)
- GPA overview

✅ **AI Predictions**
- Pass/Fail prediction
- Confidence score
- Risk assessment
- Feedback message

✅ **Reports**
- Download PDF reports
- Comprehensive analysis
- Prediction history

✅ **All Data is Individual**
- Each student only sees their own data
- No access to other students' information
- Role-based access control enforced

---

For more details, see:
- [THREE_TIER_ACCESS_GUIDE.md](./THREE_TIER_ACCESS_GUIDE.md)
- [API_DOCUMENTATION.md](./backend/API_DOCUMENTATION.md)
