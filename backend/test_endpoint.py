import requests
import json

# Test login
login_data = {'username': 'LYA100', 'password': 'LYA100'}
login_res = requests.post('http://localhost:5000/api/auth/login', json=login_data)
print(f'LOGIN: {login_res.status_code}')

if login_res.status_code == 200:
    token = login_res.json()['data']['access_token']
    print(f'TOKEN: {token[:30]}...')
    
    # Test dashboard
    headers = {'Authorization': f'Bearer {token}'}
    dash_res = requests.get('http://localhost:5000/api/student/dashboard', headers=headers)
    print(f'DASHBOARD: {dash_res.status_code}')
    
    if dash_res.status_code == 200:
        data = dash_res.json()['data']
        print(f'STUDENT_NAME: {data["student_info"]["student_name"]}')
        print(f'OVERALL_SCORE: {data["performance_metrics"]["overall_score"]}')
        print(f'ATTENDANCE: {data["performance_metrics"]["attendance_rate"]}%')
    else:
        print(f'ERROR: {dash_res.json()}')
else:
    print(f'LOGIN_ERROR: {login_res.json()}')
