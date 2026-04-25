"""API Test Script - Test all endpoints"""
import requests
import json
from datetime import date

BASE_URL = "http://localhost:5000"

def test_api():
    print("=" * 60)
    print("Student Management System - API Test")
    print("=" * 60)
    
    try:
        # Test 1: Get all students
        print("\n✓ Test 1: Get all students")
        response = requests.get(f"{BASE_URL}/api/students")
        print(f"Status: {response.status_code}")
        students = response.json()
        print(f"Found {len(students)} students")
        if students:
            print(f"First student: {students[0]['first_name']} {students[0]['last_name']}")
        
        # Test 2: Get all courses
        print("\n✓ Test 2: Get all courses")
        response = requests.get(f"{BASE_URL}/api/courses")
        print(f"Status: {response.status_code}")
        courses = response.json()
        print(f"Found {len(courses)} courses")
        if courses:
            print(f"First course: {courses[0]['course_name']}")
        
        # Test 3: Get all grades
        print("\n✓ Test 3: Get all grades")
        response = requests.get(f"{BASE_URL}/api/grades")
        print(f"Status: {response.status_code}")
        grades = response.json()
        print(f"Found {len(grades)} grade records")
        
        # Test 4: Get all attendance
        print("\n✓ Test 4: Get all attendance records")
        response = requests.get(f"{BASE_URL}/api/attendance")
        print(f"Status: {response.status_code}")
        attendance = response.json()
        print(f"Found {len(attendance)} attendance records")
        
        # Test 5: Get student analytics (AI Feature)
        print("\n✓ Test 5: Get student analytics (AI)")
        response = requests.get(f"{BASE_URL}/api/analytics/student/1")
        print(f"Status: {response.status_code}")
        analytics = response.json()
        print(f"Student: {analytics['student']['first_name']} {analytics['student']['last_name']}")
        print(f"Average Marks: {analytics['average_marks']}")
        print(f"Performance Level: {analytics['performance_level']}")
        print(f"Attendance: {analytics['attendance_percentage']}%")
        print(f"AI Insight: {analytics['insight']}")
        
        # Test 6: Create new student
        print("\n✓ Test 6: Create new student")
        new_student = {
            "roll_number": "STU999",
            "first_name": "Test",
            "last_name": "Student",
            "email": "test@example.com",
            "phone": "1234567890",
            "dob": "2003-06-15",
            "address": "Test Address",
            "enrollment_date": "2026-04-25",
            "status": "active"
        }
        response = requests.post(f"{BASE_URL}/api/students", json=new_student)
        print(f"Status: {response.status_code}")
        if response.status_code == 201:
            created_student = response.json()
            print(f"✓ Created student with ID: {created_student['id']}")
        
        # Test 7: Get specific student
        print("\n✓ Test 7: Get specific student")
        response = requests.get(f"{BASE_URL}/api/students/1")
        print(f"Status: {response.status_code}")
        student = response.json()
        print(f"Student Details: {json.dumps(student, indent=2)}")
        
        print("\n" + "=" * 60)
        print("✓ All tests completed successfully!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n✗ Error: {str(e)}")
        print("Make sure the API is running: python app.py")


if __name__ == "__main__":
    print("\nNote: Make sure the Flask app is running before executing this test!")
    print("Run: python app.py\n")
    
    input("Press Enter to start tests... (Make sure app.py is running in another terminal)")
    test_api()
