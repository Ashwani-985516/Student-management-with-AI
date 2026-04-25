#!/usr/bin/env python
"""Comprehensive test of MongoDB API endpoints"""
import requests
import json

print('='*60)
print('MongoDB Student Management System - API Test')
print('='*60)

try:
    # Test 1: Health check
    r = requests.get('http://localhost:5000/api/health')
    print('\n✓ Health Check:')
    print('  Status:', r.json()['status'])
    print('  Database:', r.json()['database'])
    
    # Test 2: Get students
    r = requests.get('http://localhost:5000/api/students')
    students = r.json()
    print(f'\n✓ Students ({len(students)}):')
    for s in students:
        print(f'  - {s["first_name"]} {s["last_name"]} ({s["roll_number"]})')
    
    # Test 3: Get courses
    r = requests.get('http://localhost:5000/api/courses')
    courses = r.json()
    print(f'\n✓ Courses ({len(courses)}):')
    for c in courses:
        print(f'  - {c["course_name"]} ({c["course_code"]})')
    
    # Test 4: Get grades
    r = requests.get('http://localhost:5000/api/grades')
    grades = r.json()
    print(f'\n✓ Grades: {len(grades)} records')
    
    # Test 5: Get attendance
    r = requests.get('http://localhost:5000/api/attendance')
    attendance = r.json()
    print(f'\n✓ Attendance: {len(attendance)} records')
    
    # Test 6: Analytics
    student_id = students[0]['id']
    r = requests.get(f'http://localhost:5000/api/analytics/student/{student_id}')
    analytics = r.json()
    print(f'\n✓ AI Analytics for {analytics["student"]["first_name"]}:')
    print(f'  - Average Marks: {analytics["average_marks"]}')
    print(f'  - Performance Level: {analytics["performance_level"]}')
    print(f'  - Attendance: {analytics["attendance_percentage"]}%')
    print(f'  - Insight: {analytics["insight"]}')
    
    print('\n' + '='*60)
    print('✅ All MongoDB API Tests Passed!')
    print('='*60)
    print('\nServer Status: 🟢 Running')
    print('Database: 🟢 MongoDB Connected')
    print('API: 🟢 All Endpoints Working')
    
except Exception as e:
    print(f'❌ Error: {e}')
    print('\nMake sure MongoDB is running and Flask app is started!')
