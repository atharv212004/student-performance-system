#!/usr/bin/env python3
"""
Quick API Testing Script
Test the complete authentication and student registration flow
"""

import requests
import json

BASE_URL = "http://localhost:5000/api"

def print_response(title, response):
    """Pretty print API response"""
    print(f"\n{'='*60}")
    print(f"{title}")
    print(f"{'='*60}")
    print(f"Status: {response.status_code}")
    try:
        print(json.dumps(response.json(), indent=2))
    except:
        print(response.text)

def test_existing_student_login():
    """Test 1: Login with existing dataset student"""
    print("\n[TEST 1] Login with Existing Dataset Student")
    login_data = {
        "username": "LYA100",
        "password": "LYA100"
    }
    response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
    print_response("Existing Student Login (LYA100)", response)
    return response.json()['data']['access_token'] if response.status_code == 200 else None

def test_faculty_login():
    """Test 2: Faculty login"""
    print("\n[TEST 2] Faculty Login")
    login_data = {
        "username": "faculty@demo.com",
        "password": "faculty123"
    }
    response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
    print_response("Faculty Login", response)
    return response.json()['data']['access_token'] if response.status_code == 200 else None

def test_register_new_student(faculty_token):
    """Test 3: Register new student (Faculty only)"""
    print("\n[TEST 3] Register New Student")
    headers = {"Authorization": f"Bearer {faculty_token}"}
    new_student = {
        "student_id": "DEMO2024",
        "student_name": "Demo Student 2024",
        "gender": "Female",
        "age": 20,
        "study_hours": 28,
        "attendance_percentage": 90,
        "internal_marks": 80,
        "assignment_score": 85,
        "previous_sem_marks": 78,
        "class_participation": "Yes",
        "extracurricular_activity": "Yes",
        "final_exam_marks": 87,
        "result": "Pass"
    }
    response = requests.post(f"{BASE_URL}/faculty/register-new-student", 
                            json=new_student, 
                            headers=headers)
    print_response("New Student Registration", response)
    return response.json()['data'] if response.status_code == 201 else None

def test_new_student_login(student_id):
    """Test 4: Login with newly registered student"""
    print(f"\n[TEST 4] Login with Newly Registered Student ({student_id})")
    login_data = {
        "username": student_id,
        "password": student_id
    }
    response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
    print_response(f"New Student Login ({student_id})", response)
    return response.json()['data']['access_token'] if response.status_code == 200 else None

def test_student_dashboard(student_token):
    """Test 5: Get student dashboard"""
    print("\n[TEST 5] Get Student Dashboard")
    headers = {"Authorization": f"Bearer {student_token}"}
    response = requests.get(f"{BASE_URL}/student/dashboard", headers=headers)
    print_response("Student Dashboard", response)

def test_faculty_analytics(faculty_token):
    """Test 6: Get faculty analytics"""
    print("\n[TEST 6] Get Faculty Analytics")
    headers = {"Authorization": f"Bearer {faculty_token}"}
    response = requests.get(f"{BASE_URL}/faculty/analytics", headers=headers)
    print_response("Faculty Analytics", response)

def test_get_all_students(faculty_token):
    """Test 7: Get all students (paginated)"""
    print("\n[TEST 7] Get All Students (Faculty View)")
    headers = {"Authorization": f"Bearer {faculty_token}"}
    response = requests.get(f"{BASE_URL}/faculty/students?page=1&per_page=5", headers=headers)
    print_response("Faculty - All Students", response)

def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("STUDENT PERFORMANCE SYSTEM - API TEST SUITE")
    print("="*60)
    
    # Test existing student login
    existing_student_token = test_existing_student_login()
    
    # Test faculty login
    faculty_token = test_faculty_login()
    
    if faculty_token:
        # Test new student registration
        new_student_data = test_register_new_student(faculty_token)
        
        if new_student_data:
            student_id = new_student_data['user']['student_id']
            # Test new student login
            new_student_token = test_new_student_login(student_id)
            
            if new_student_token:
                # Test student dashboard
                test_student_dashboard(new_student_token)
    
    # Test faculty endpoints
    if faculty_token:
        test_faculty_analytics(faculty_token)
        test_get_all_students(faculty_token)
    
    # Test existing student dashboard
    if existing_student_token:
        test_student_dashboard(existing_student_token)
    
    print("\n" + "="*60)
    print("ALL TESTS COMPLETED")
    print("="*60)

if __name__ == "__main__":
    main()
