"""Script to seed sample data into MongoDB database"""
from app import Student, Course, Grade, Attendance, Assignment, Teacher, Notification, Resource, AcademicCalendar
from datetime import date, timedelta
from werkzeug.security import generate_password_hash

def seed_database():
    # Clear existing data
    AcademicCalendar.drop_collection()
    Resource.drop_collection()
    Notification.drop_collection()
    Assignment.drop_collection()
    Attendance.drop_collection()
    Grade.drop_collection()
    Course.drop_collection()
    Teacher.drop_collection()
    Student.drop_collection()
    
    print("✓ Cleared existing collections")
    
    # Add sample students
    students = [
        Student(
            roll_number='STU001',
            first_name='Raj',
            last_name='Kumar',
            email='raj.kumar@example.com',
            phone='9876543210',
            dob=date(2002, 5, 15),
            address='123 Main St, City',
            enrollment_date=date(2022, 1, 1),
            status='active',
            password_hash=generate_password_hash('password123')
        ),
        Student(
            roll_number='STU002',
            first_name='Priya',
            last_name='Singh',
            email='priya.singh@example.com',
            phone='9876543211',
            dob=date(2002, 7, 20),
            address='456 Oak Ave, City',
            enrollment_date=date(2022, 1, 1),
            status='active',
            password_hash=generate_password_hash('password123')
        ),
        Student(
            roll_number='STU003',
            first_name='Arjun',
            last_name='Patel',
            email='arjun.patel@example.com',
            phone='9876543212',
            dob=date(2003, 3, 10),
            address='789 Pine Rd, City',
            enrollment_date=date(2023, 1, 1),
            status='active',
            password_hash=generate_password_hash('password123')
        ),
    ]
    
    for student in students:
        student.save()
    
    print(f"✓ Added {len(students)} students")
    
    # Add sample teacher
    teacher = Teacher(
        employee_id='EMP001',
        first_name='Dr. Sharma',
        last_name='Verma',
        email='sharma.verma@university.edu',
        phone='9876543200',
        department='Computer Science',
        password_hash=generate_password_hash('teacher123')
    )
    teacher.save()
    
    print("✓ Added 1 teacher")
    
    # Add sample courses
    courses = [
        Course(
            course_code='CS101',
            course_name='Introduction to Programming',
            description='Learn the basics of programming',
            credits=3,
            instructor='Dr. Sharma',
            semester='Spring 2026'
        ),
        Course(
            course_code='CS201',
            course_name='Data Structures',
            description='Advanced data structures and algorithms',
            credits=4,
            instructor='Prof. Gupta',
            semester='Spring 2026'
        ),
        Course(
            course_code='MATH101',
            course_name='Calculus I',
            description='Differential and integral calculus',
            credits=4,
            instructor='Dr. Verma',
            semester='Spring 2026'
        ),
    ]
    
    for course in courses:
        course.save()
    
    print(f"✓ Added {len(courses)} courses")
    
    # Add sample grades
    grades_data = [
        (students[0], courses[0], 92),
        (students[0], courses[1], 88),
        (students[0], courses[2], 95),
        (students[1], courses[0], 78),
        (students[1], courses[1], 82),
        (students[1], courses[2], 75),
        (students[2], courses[0], 65),
        (students[2], courses[1], 70),
        (students[2], courses[2], 68),
    ]
    
    grades = []
    for student, course, marks in grades_data:
        grade = Grade(
            student=student,
            course=course,
            marks_obtained=marks,
            total_marks=100
        )
        grade.calculate_grade()
        grade.save()
        grades.append(grade)
    
    print(f"✓ Added {len(grades)} grades")
    
    # Add sample attendance records
    attendance_records = []
    start_date = date(2026, 1, 1)
    
    for student in students:
        for course in courses:
            for i in range(20):  # 20 classes
                attendance_date = start_date + timedelta(days=i*2)
                status = 'present' if i % 3 != 0 else ('absent' if i % 5 == 0 else 'leave')
                attendance = Attendance(
                    student=student,
                    course=course,
                    attendance_date=attendance_date,
                    status=status
                )
                attendance.save()
                attendance_records.append(attendance)
    
    print(f"✓ Added {len(attendance_records)} attendance records")
    
    # Add sample assignments
    assignments_data = [
        (students[0], courses[0], 'Programming Assignment 1', 90),
        (students[0], courses[1], 'Data Structures Lab', 85),
        (students[1], courses[0], 'Programming Assignment 1', 80),
        (students[1], courses[2], 'Calculus Homework', 72),
        (students[2], courses[1], 'Data Structures Lab', 68),
        (students[2], courses[2], 'Calculus Homework', 65),
    ]
    
    assignments = []
    for student, course, name, marks in assignments_data:
        assignment = Assignment(
            student=student,
            course=course,
            assignment_name=name,
            marks_obtained=marks,
            total_marks=100
        )
        assignment.save()
        assignments.append(assignment)
    
    print(f"✓ Added {len(assignments)} assignments")
    
    # Add sample resources
    resources_data = [
        {
            'title': 'Introduction to Programming Notes',
            'description': 'Complete lecture notes for CS101',
            'type': 'notes',
            'content': 'https://example.com/cs101-notes.pdf',
            'course': courses[0],
            'uploaded_by': str(teacher.id)
        },
        {
            'title': 'ChatGPT for Research',
            'description': 'AI tool for academic research and writing',
            'type': 'ai_tool',
            'content': 'https://chat.openai.com/',
            'course': None,
            'uploaded_by': str(teacher.id)
        },
        {
            'title': 'Data Structures Study Guide',
            'description': 'Comprehensive guide for data structures',
            'type': 'resource',
            'content': 'https://example.com/ds-guide.pdf',
            'course': courses[1],
            'uploaded_by': str(teacher.id)
        }
    ]
    
    resources = []
    for res_data in resources_data:
        resource = Resource(**res_data)
        resource.save()
        resources.append(resource)
    
    print(f"✓ Added {len(resources)} resources")
    
    # Add sample calendar events
    calendar_events = [
        {
            'title': 'Mid-term Examination',
            'description': 'CS101 Mid-term Exam',
            'event_date': date(2026, 4, 15),
            'event_type': 'exam',
            'course': courses[0],
            'created_by': str(teacher.id)
        },
        {
            'title': 'Project Submission Deadline',
            'description': 'Final project submission for all courses',
            'event_date': date(2026, 5, 30),
            'event_type': 'deadline',
            'course': None,
            'created_by': str(teacher.id)
        },
        {
            'title': 'Spring Break',
            'description': 'University holiday',
            'event_date': date(2026, 3, 20),
            'event_type': 'holiday',
            'course': None,
            'created_by': str(teacher.id)
        }
    ]
    
    calendar_list = []
    for event_data in calendar_events:
        event = AcademicCalendar(**event_data)
        event.save()
        calendar_list.append(event)
    
    print(f"✓ Added {len(calendar_list)} calendar events")
    
    print("\n" + "=" * 60)
    print("✓ MongoDB Database seeded successfully!")
    print("=" * 60)
    print(f"Summary:")
    print(f"  - {len(students)} students")
    print(f"  - 1 teacher")
    print(f"  - {len(courses)} courses")
    print(f"  - {len(grades)} grades")
    print(f"  - {len(attendance_records)} attendance records")
    print(f"  - {len(assignments)} assignments")
    print(f"  - {len(resources)} resources")
    print(f"  - {len(calendar_list)} calendar events")
    print("=" * 60)


if __name__ == '__main__':
    seed_database()
