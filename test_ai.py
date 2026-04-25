import requests

# Get all students
response = requests.get('http://127.0.0.1:5000/api/students')
students = response.json()

print("Students in the system:")
for student in students:
    print(f"{student['first_name']} {student['last_name']}: {student['id']}")

# Test analytics for second student
if len(students) > 1:
    student_id = students[1]['id']
    response = requests.get(f'http://127.0.0.1:5000/api/analytics/student/{student_id}')
    analytics = response.json()

    print(f"\nAI Analytics for {analytics['student']['first_name']} {analytics['student']['last_name']}:")
    print(f"Current Average Marks: {analytics['current_average_marks']:.2f}")
    print(f"Predicted Final Performance: {analytics['predicted_final_performance']:.2f}")
    print(f"Performance Level: {analytics['performance_level']}")
    print(f"Attendance Percentage: {analytics['attendance_percentage']:.1f}%")
    print(f"Average Assignment Score: {analytics['average_assignment_score']:.1f}")
    print(f"Recommendations: {', '.join(analytics['recommendations'])}")
    print(f"Insight: {analytics['insight']}")