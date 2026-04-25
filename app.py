from flask import Flask, render_template, request, jsonify, redirect, url_for, session, flash
from flask_cors import CORS
from mongoengine import connect, Document, StringField, IntField, FloatField, DateField, DateTimeField, ReferenceField, ListField, EmbeddedDocument, EmbeddedDocumentField, BooleanField
from mongoengine.errors import ValidationError, NotUniqueError, DoesNotExist
import os
from datetime import datetime, date
from dotenv import load_dotenv
import numpy as np
from ai_model import predict_performance, generate_recommendations, train_model
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
import io
import base64

load_dotenv()

app = Flask(__name__, template_folder='templates', static_folder='static')
CORS(app)
jwt = JWTManager(app)

# JWT Secret Key
app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'your-secret-key-change-in-production')

# ==================== DATABASE COpipNFIGURATION ====================

MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/student_management')

try:
    connect(host=MONGO_URI)
    print("✓ Connected to MongoDB successfully!")
except Exception as e:
    print(f"✗ MongoDB connection error: {e}")
    print("Make sure MongoDB is running!")

# ==================== DATABASE MODELS ====================

class Student(Document):
    roll_number = StringField(required=True, unique=True)
    first_name = StringField(required=True)
    last_name = StringField(required=True)
    email = StringField(required=True, unique=True)
    phone = StringField()
    dob = DateField()
    address = StringField()
    enrollment_date = DateField(required=True)
    status = StringField(default='active')  # active, inactive, graduated
    password_hash = StringField(required=True)
    role = StringField(default='student')  # student or teacher
    created_at = DateTimeField(default=datetime.utcnow)
    updated_at = DateTimeField(default=datetime.utcnow)
    
    meta = {
        'collection': 'students',
        'indexes': ['roll_number', 'email']
    }
    
    
    def to_dict(self):
        return {
            'id': str(self.id),
            'roll_number': self.roll_number,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'email': self.email,
            'phone': self.phone,
            'dob': self.dob.isoformat() if self.dob else None,
            'address': self.address,
            'enrollment_date': self.enrollment_date.isoformat(),
            'status': self.status,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }


class Teacher(Document):
    employee_id = StringField(required=True, unique=True)
    first_name = StringField(required=True)
    last_name = StringField(required=True)
    email = StringField(required=True, unique=True)
    phone = StringField(required=True)
    department = StringField()
    password_hash = StringField(required=True)
    role = StringField(default='teacher')
    created_at = DateTimeField(default=datetime.utcnow)
    updated_at = DateTimeField(default=datetime.utcnow)
    
    meta = {
        'collection': 'teachers',
        'indexes': ['employee_id', 'email']
    }
    
    def to_dict(self):
        return {
            'id': str(self.id),
            'employee_id': self.employee_id,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'email': self.email,
            'phone': self.phone,
            'department': self.department,
            'role': self.role,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }


class Course(Document):
    course_code = StringField(required=True, unique=True)
    course_name = StringField(required=True)
    description = StringField()
    credits = IntField(required=True)
    instructor = StringField(required=True)
    semester = StringField(required=True)
    
    meta = {
        'collection': 'courses',
        'indexes': ['course_code']
    }
    
    def to_dict(self):
        return {
            'id': str(self.id),
            'course_code': self.course_code,
            'course_name': self.course_name,
            'description': self.description,
            'credits': self.credits,
            'instructor': self.instructor,
            'semester': self.semester
        }


class Grade(Document):
    student = ReferenceField(Student, required=True)
    course = ReferenceField(Course, required=True)
    marks_obtained = FloatField(required=True)
    total_marks = FloatField(default=100)
    grade = StringField()  # A, B, C, D, F
    date_recorded = DateTimeField(default=datetime.utcnow)
    
    meta = {
        'collection': 'grades',
        'indexes': ['student', 'course']
    }
    
    def calculate_grade(self):
        """Calculate letter grade based on marks"""
        percentage = (self.marks_obtained / self.total_marks) * 100
        if percentage >= 90:
            self.grade = 'A'
        elif percentage >= 80:
            self.grade = 'B'
        elif percentage >= 70:
            self.grade = 'C'
        elif percentage >= 60:
            self.grade = 'D'
        else:
            self.grade = 'F'
        return self.grade
    
    def to_dict(self):
        return {
            'id': str(self.id),
            'student_id': str(self.student.id),
            'course_id': str(self.course.id),
            'marks_obtained': self.marks_obtained,
            'total_marks': self.total_marks,
            'grade': self.grade,
            'date_recorded': self.date_recorded.isoformat()
        }


class Attendance(Document):
    student = ReferenceField(Student, required=True)
    course = ReferenceField(Course, required=True)
    attendance_date = DateField(required=True)
    status = StringField(required=True)  # present, absent, leave
    
    meta = {
        'collection': 'attendance',
        'indexes': ['student', 'course', 'attendance_date']
    }
    
    def to_dict(self):
        return {
            'id': str(self.id),
            'student_id': str(self.student.id),
            'course_id': str(self.course.id),
            'attendance_date': self.attendance_date.isoformat(),
            'status': self.status
        }


class Assignment(Document):
    student = ReferenceField(Student, required=True)
    course = ReferenceField(Course, required=True)
    assignment_name = StringField(required=True)
    marks_obtained = FloatField(required=True)
    total_marks = FloatField(default=100)
    submission_date = DateTimeField(default=datetime.utcnow)
    
    meta = {
        'collection': 'assignments',
        'indexes': ['student', 'course']
    }
    
    def to_dict(self):
        return {
            'id': str(self.id),
            'student_id': str(self.student.id),
            'course_id': str(self.course.id),
            'assignment_name': self.assignment_name,
            'marks_obtained': self.marks_obtained,
            'total_marks': self.total_marks,
            'submission_date': self.submission_date.isoformat()
        }



class Notification(Document):
    user_id = StringField(required=True)  # Can be student or teacher ID
    user_type = StringField(required=True)  # 'student' or 'teacher'
    title = StringField(required=True)
    message = StringField(required=True)
    type = StringField(required=True)  # 'attendance', 'marks', 'assignment', 'general'
    is_read = BooleanField(default=False)
    created_at = DateTimeField(default=datetime.utcnow)
    
    meta = {
        'collection': 'notifications',
        'indexes': ['user_id', 'user_type', 'is_read']
    }
    
    def to_dict(self):
        return {
            'id': str(self.id),
            'user_id': self.user_id,
            'user_type': self.user_type,
            'title': self.title,
            'message': self.message,
            'type': self.type,
            'is_read': self.is_read,
            'created_at': self.created_at.isoformat()
        }


class Project(Document):
    student = ReferenceField(Student, required=True)
    title = StringField(required=True)
    description = StringField()
    submission_type = StringField(required=True)  # 'link', 'pdf', 'ppt'
    submission_content = StringField(required=True)  # URL or file path
    course = ReferenceField(Course, required=True)
    status = StringField(default='submitted')  # submitted, reviewed, approved
    feedback = StringField()
    submitted_at = DateTimeField(default=datetime.utcnow)
    
    meta = {
        'collection': 'projects',
        'indexes': ['student', 'course']
    }
    
    def to_dict(self):
        return {
            'id': str(self.id),
            'student_id': str(self.student.id),
            'title': self.title,
            'description': self.description,
            'submission_type': self.submission_type,
            'submission_content': self.submission_content,
            'course_id': str(self.course.id),
            'status': self.status,
            'feedback': self.feedback,
            'submitted_at': self.submitted_at.isoformat()
        }


class Resource(Document):
    title = StringField(required=True)
    description = StringField()
    type = StringField(required=True)  # 'notes', 'resource', 'ai_tool'
    content = StringField()  # URL or content
    course = ReferenceField(Course)
    uploaded_by = StringField(required=True)  # Teacher ID
    created_at = DateTimeField(default=datetime.utcnow)
    
    meta = {
        'collection': 'resources',
        'indexes': ['course', 'uploaded_by', 'type']
    }
    
    def to_dict(self):
        return {
            'id': str(self.id),
            'title': self.title,
            'description': self.description,
            'type': self.type,
            'content': self.content,
            'course_id': str(self.course.id) if self.course else None,
            'uploaded_by': self.uploaded_by,
            'created_at': self.created_at.isoformat()
        }


class AcademicCalendar(Document):
    title = StringField(required=True)
    description = StringField()
    event_date = DateField(required=True)
    event_type = StringField(required=True)  # 'exam', 'holiday', 'deadline', 'event'
    course = ReferenceField(Course)
    created_by = StringField(required=True)  # Teacher ID
    created_at = DateTimeField(default=datetime.utcnow)
    
    meta = {
        'collection': 'academic_calendar',
        'indexes': ['event_date', 'event_type']
    }
    
    def to_dict(self):
        return {
            'id': str(self.id),
            'title': self.title,
            'description': self.description,
            'event_date': self.event_date.isoformat(),
            'event_type': self.event_type,
            'course_id': str(self.course.id) if self.course else None,
            'created_by': self.created_by,
            'created_at': self.created_at.isoformat()
        }


# ==================== AUTHENTICATION ROUTES ====================

@app.route('/api/auth/register/student', methods=['POST'])
def register_student():
    data = request.json
    try:
        hashed_password = generate_password_hash(data['password'])
        student = Student(
            roll_number=data['roll_number'],
            first_name=data['first_name'],
            last_name=data['last_name'],
            email=data['email'],
            phone=data.get('phone'),
            dob=datetime.strptime(data['dob'], '%Y-%m-%d').date() if data.get('dob') else None,
            address=data.get('address'),
            enrollment_date=datetime.strptime(data['enrollment_date'], '%Y-%m-%d').date(),
            password_hash=hashed_password,
            status='active'
        )
        student.save()
        return jsonify({'message': 'Student registered successfully', 'student_id': str(student.id)}), 201
    except NotUniqueError:
        return jsonify({'error': 'Roll number or email already exists'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@app.route('/api/auth/register/teacher', methods=['POST'])
def register_teacher():
    data = request.json
    try:
        hashed_password = generate_password_hash(data['password'])
        teacher = Teacher(
            employee_id=data['employee_id'],
            first_name=data['first_name'],
            last_name=data['last_name'],
            email=data['email'],
            phone=data['phone'],
            department=data.get('department'),
            password_hash=hashed_password
        )
        teacher.save()
        return jsonify({'message': 'Teacher registered successfully', 'teacher_id': str(teacher.id)}), 201
    except NotUniqueError:
        return jsonify({'error': 'Employee ID or email already exists'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email')
    password = data.get('password')
    
    # Check if student
    student = Student.objects(email=email).first()
    if student and check_password_hash(student.password_hash, password):
        access_token = create_access_token(identity={'id': str(student.id), 'role': 'student', 'email': student.email})
        return jsonify({'access_token': access_token, 'user': student.to_dict()}), 200
    
    # Check if teacher
    teacher = Teacher.objects(email=email).first()
    if teacher and check_password_hash(teacher.password_hash, password):
        access_token = create_access_token(identity={'id': str(teacher.id), 'role': 'teacher', 'email': teacher.email})
        return jsonify({'access_token': access_token, 'user': teacher.to_dict()}), 200
    
    return jsonify({'error': 'Invalid credentials'}), 401


@app.route('/api/auth/me', methods=['GET'])
@jwt_required()
def get_current_user():
    current_user = get_jwt_identity()
    user_id = current_user['id']
    role = current_user['role']
    
    if role == 'student':
        user = Student.objects(id=user_id).first()
    else:
        user = Teacher.objects(id=user_id).first()
    
    if user:
        return jsonify(user.to_dict()), 200
    return jsonify({'error': 'User not found'}), 404


# ==================== WEB ROUTES ====================

@app.route('/')
def home():
    return render_template('login.html')

@app.route('/login')
def login_page():
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/student/dashboard')
def student_dashboard():
    return render_template('student_dashboard.html')

@app.route('/teacher/dashboard')
def teacher_dashboard():
    return render_template('teacher_dashboard.html')

@app.route('/analytics')
def analytics():
    return render_template('analytics.html')

@app.route('/reports')
def reports():
    return render_template('reports.html')

@app.route('/calendar')
def calendar():
    return render_template('calendar.html')

@app.route('/resources')
def resources_page():
    return render_template('resources.html')

@app.route('/ai-tools')
def ai_tools():
    return render_template('ai_tools.html')


# ==================== API ROUTES ====================

@app.route('/api/st' \
'udents', methods=['GET', 'POST'])
def students():
    if request.method == 'GET':
        try:
            students_list = Student.objects()
            return jsonify([student.to_dict() for student in students_list]), 200
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    if request.method == 'POST':
        data = request.json
        try:
            new_student = Student(
                roll_number=data['roll_number'],
                first_name=data['first_name'],
                last_name=data['last_name'],
                email=data['email'],
                phone=data.get('phone'),
                dob=datetime.strptime(data['dob'], '%Y-%m-%d').date() if data.get('dob') else None,
                address=data.get('address'),
                enrollment_date=datetime.strptime(data['enrollment_date'], '%Y-%m-%d').date(),
                status=data.get('status', 'active')
            )
            new_student.save()
            return jsonify(new_student.to_dict()), 201
        except NotUniqueError:
            return jsonify({'error': 'Roll number or email already exists'}), 400
        except ValidationError as e:
            return jsonify({'error': str(e)}), 400
        except Exception as e:
            return jsonify({'error': str(e)}), 400


@app.route('/api/students/<student_id>', methods=['GET', 'PUT', 'DELETE'])
def student_detail(student_id):
    try:
        student = Student.objects.get(id=student_id)
    except DoesNotExist:
        return jsonify({'error': 'Student not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    
    if request.method == 'GET':
        return jsonify(student.to_dict()), 200
    
    if request.method == 'PUT':
        data = request.json
        try:
            student.first_name = data.get('first_name', student.first_name)
            student.last_name = data.get('last_name', student.last_name)
            student.email = data.get('email', student.email)
            student.phone = data.get('phone', student.phone)
            student.status = data.get('status', student.status)
            student.updated_at = datetime.utcnow()
            student.save()
            return jsonify(student.to_dict()), 200
        except ValidationError as e:
            return jsonify({'error': str(e)}), 400
        except Exception as e:
            return jsonify({'error': str(e)}), 400
    
    if request.method == 'DELETE':
        try:
            student.delete()
            return '', 204
        except Exception as e:
            return jsonify({'error': str(e)}), 400


@app.route('/api/courses', methods=['GET', 'POST'])
def courses():
    if request.method == 'GET':
        try:
            courses_list = Course.objects()
            return jsonify([course.to_dict() for course in courses_list]), 200
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    if request.method == 'POST':
        data = request.json
        try:
            new_course = Course(
                course_code=data['course_code'],
                course_name=data['course_name'],
                description=data.get('description'),
                credits=data['credits'],
                instructor=data['instructor'],
                semester=data['semester']
            )
            new_course.save()
            return jsonify(new_course.to_dict()), 201
        except NotUniqueError:
            return jsonify({'error': 'Course code already exists'}), 400
        except ValidationError as e:
            return jsonify({'error': str(e)}), 400
        except Exception as e:
            return jsonify({'error': str(e)}), 400


@app.route('/api/grades', methods=['GET', 'POST'])
def grades():
    if request.method == 'GET':
        try:
            grades_list = Grade.objects()
            return jsonify([grade.to_dict() for grade in grades_list]), 200
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    if request.method == 'POST':
        data = request.json
        try:
            student = Student.objects.get(id=data['student_id'])
            course = Course.objects.get(id=data['course_id'])
            
            new_grade = Grade(
                student=student,
                course=course,
                marks_obtained=data['marks_obtained'],
                total_marks=data.get('total_marks', 100)
            )
            new_grade.calculate_grade()
            new_grade.save()
            return jsonify(new_grade.to_dict()), 201
        except DoesNotExist:
            return jsonify({'error': 'Student or Course not found'}), 404
        except ValidationError as e:
            return jsonify({'error': str(e)}), 400
        except Exception as e:
            return jsonify({'error': str(e)}), 400


@app.route('/api/attendance', methods=['GET', 'POST'])
def attendance():
    if request.method == 'GET':
        try:
            attendance_list = Attendance.objects()
            return jsonify([record.to_dict() for record in attendance_list]), 200
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    if request.method == 'POST':
        data = request.json
        try:
            student = Student.objects.get(id=data['student_id'])
            course = Course.objects.get(id=data['course_id'])
            
            new_attendance = Attendance(
                student=student,
                course=course,
                attendance_date=datetime.strptime(data['attendance_date'], '%Y-%m-%d').date(),
                status=data['status']
            )
            new_attendance.save()
            return jsonify(new_attendance.to_dict()), 201
        except DoesNotExist:
            return jsonify({'error': 'Student or Course not found'}), 404
        except ValidationError as e:
            return jsonify({'error': str(e)}), 400
        except Exception as e:
            return jsonify({'error': str(e)}), 400


@app.route('/api/assignments', methods=['GET', 'POST'])
def assignments():
    if request.method == 'GET':
        try:
            assignments_list = Assignment.objects()
            return jsonify([assignment.to_dict() for assignment in assignments_list]), 200
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    if request.method == 'POST':
        data = request.json
        try:
            student = Student.objects.get(id=data['student_id'])
            course = Course.objects.get(id=data['course_id'])
            
            new_assignment = Assignment(
                student=student,
                course=course,
                assignment_name=data['assignment_name'],
                marks_obtained=data['marks_obtained'],
                total_marks=data.get('total_marks', 100)
            )
            new_assignment.save()
            return jsonify(new_assignment.to_dict()), 201
        except DoesNotExist:
            return jsonify({'error': 'Student or Course not found'}), 404
        except ValidationError as e:
            return jsonify({'error': str(e)}), 400
        except Exception as e:
            return jsonify({'error': str(e)}), 400


@app.route('/api/analytics/student/<student_id>', methods=['GET'])
def student_analytics(student_id):
    """AI-powered analytics for a student"""
    try:
        student = Student.objects.get(id=student_id)
    except DoesNotExist:
        return jsonify({'error': 'Student not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    
    try:
        grades = Grade.objects(student=student)
        attendance_records = Attendance.objects(student=student)
        assignments = Assignment.objects(student=student)
        
        if not grades:
            return jsonify({'error': 'No grades found for this student'}), 404
        
        # Calculate current metrics
        avg_marks = np.mean([g.marks_obtained for g in grades])
        
        total_classes = len(attendance_records)
        present_days = len([a for a in attendance_records if a.status == 'present'])
        attendance_percentage = (present_days / total_classes * 100) if total_classes > 0 else 0
        
        avg_assignment = np.mean([a.marks_obtained for a in assignments]) if assignments else 0
        
        # AI Prediction
        predicted_performance = predict_performance(avg_marks, attendance_percentage, avg_assignment)
        
        # Performance level
        performance_level = 'Excellent' if predicted_performance >= 80 else 'Good' if predicted_performance >= 70 else 'Average' if predicted_performance >= 60 else 'Needs Improvement'
        
        # Recommendations
        recommendations = generate_recommendations(predicted_performance, avg_marks, attendance_percentage)
        
        analytics = {
            'student': student.to_dict(),
            'current_average_marks': round(avg_marks, 2),
            'predicted_final_performance': round(predicted_performance, 2),
            'performance_level': performance_level,
            'attendance_percentage': round(attendance_percentage, 2),
            'average_assignment_score': round(avg_assignment, 2),
            'total_courses': len(set(g.course.id for g in grades)),
            'recommendations': recommendations,
            'insight': f"{student.first_name} is predicted to achieve {round(predicted_performance, 1)}% in final exams. {recommendations[0] if recommendations else ''}"
        }
        
        return jsonify(analytics), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/train-model', methods=['POST'])
def train_model_endpoint():
    """Train the AI model with current data"""
    try:
        success = train_model()
        if success:
            return jsonify({'message': 'Model trained successfully'}), 200
        else:
            return jsonify({'error': 'Not enough data to train model'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/')
def index():
    return jsonify({'message': 'Student Management System API is running with MongoDB!'}), 200


@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'database': 'MongoDB',
        'timestamp': datetime.utcnow().isoformat()
    }), 200


# ==================== NOTIFICATIONS ====================

@app.route('/api/notifications', methods=['GET', 'POST'])
@jwt_required()
def notifications():
    current_user = get_jwt_identity()
    user_id = current_user['id']
    role = current_user['role']
    
    if request.method == 'GET':
        try:
            notifications_list = Notification.objects(user_id=user_id, user_type=role)
            return jsonify([n.to_dict() for n in notifications_list]), 200
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    if request.method == 'POST':
        if role != 'teacher':
            return jsonify({'error': 'Only teachers can create notifications'}), 403
        
        data = request.json
        try:
            notification = Notification(
                user_id=data['user_id'],
                user_type=data['user_type'],
                title=data['title'],
                message=data['message'],
                type=data['type']
            )
            notification.save()
            return jsonify(notification.to_dict()), 201
        except Exception as e:
            return jsonify({'error': str(e)}), 400


@app.route('/api/notifications/<notification_id>/read', methods=['PUT'])
@jwt_required()
def mark_notification_read(notification_id):
    current_user = get_jwt_identity()
    user_id = current_user['id']
    role = current_user['role']
    
    try:
        notification = Notification.objects.get(id=notification_id, user_id=user_id, user_type=role)
        notification.is_read = True
        notification.save()
        return jsonify({'message': 'Notification marked as read'}), 200
    except DoesNotExist:
        return jsonify({'error': 'Notification not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 400


# ==================== PROJECTS ====================

@app.route('/api/projects', methods=['GET', 'POST'])
@jwt_required()
def projects():
    current_user = get_jwt_identity()
    user_id = current_user['id']
    role = current_user['role']
    
    if request.method == 'GET':
        try:
            if role == 'student':
                projects_list = Project.objects(student=user_id)
            else:
                projects_list = Project.objects()  # Teachers can see all
            return jsonify([p.to_dict() for p in projects_list]), 200
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    if request.method == 'POST':
        if role != 'student':
            return jsonify({'error': 'Only students can submit projects'}), 403
        
        data = request.json
        try:
            student = Student.objects.get(id=user_id)
            course = Course.objects.get(id=data['course_id'])
            
            project = Project(
                student=student,
                title=data['title'],
                description=data.get('description'),
                submission_type=data['submission_type'],
                submission_content=data['submission_content'],
                course=course
            )
            project.save()
            return jsonify(project.to_dict()), 201
        except DoesNotExist:
            return jsonify({'error': 'Student or Course not found'}), 404
        except Exception as e:
            return jsonify({'error': str(e)}), 400


# ==================== RESOURCES ====================

@app.route('/api/resources', methods=['GET', 'POST'])
@jwt_required()
def resources():
    current_user = get_jwt_identity()
    role = current_user['role']
    
    if request.method == 'GET':
        try:
            resources_list = Resource.objects()
            return jsonify([r.to_dict() for r in resources_list]), 200
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    if request.method == 'POST':
        if role != 'teacher':
            return jsonify({'error': 'Only teachers can upload resources'}), 403
        
        data = request.json
        try:
            resource = Resource(
                title=data['title'],
                description=data.get('description'),
                type=data['type'],
                content=data['content'],
                course=Course.objects.get(id=data['course_id']) if data.get('course_id') else None,
                uploaded_by=current_user['id']
            )
            resource.save()
            return jsonify(resource.to_dict()), 201
        except DoesNotExist:
            return jsonify({'error': 'Course not found'}), 404
        except Exception as e:
            return jsonify({'error': str(e)}), 400


# ==================== ACADEMIC CALENDAR ====================

@app.route('/api/calendar', methods=['GET', 'POST'])
@jwt_required()
def academic_calendar():
    current_user = get_jwt_identity()
    role = current_user['role']
    
    if request.method == 'GET':
        try:
            calendar_list = AcademicCalendar.objects()
            return jsonify([c.to_dict() for c in calendar_list]), 200
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    if request.method == 'POST':
        if role != 'teacher':
            return jsonify({'error': 'Only teachers can add calendar events'}), 403
        
        data = request.json
        try:
            calendar_event = AcademicCalendar(
                title=data['title'],
                description=data.get('description'),
                event_date=datetime.strptime(data['event_date'], '%Y-%m-%d').date(),
                event_type=data['event_type'],
                course=Course.objects.get(id=data['course_id']) if data.get('course_id') else None,
                created_by=current_user['id']
            )
            calendar_event.save()
            return jsonify(calendar_event.to_dict()), 201
        except DoesNotExist:
            return jsonify({'error': 'Course not found'}), 404
        except Exception as e:
            return jsonify({'error': str(e)}), 400


# ==================== REPORTS ====================

@app.route('/api/reports/student/<student_id>', methods=['GET'])
@jwt_required()
def generate_student_report(student_id):
    import matplotlib.pyplot as plt
    
    current_user = get_jwt_identity()
    role = current_user['role']
    
    if role != 'teacher':
        return jsonify({'error': 'Only teachers can generate reports'}), 403
    
    try:
        student = Student.objects.get(id=student_id)
        grades = Grade.objects(student=student)
        attendance_records = Attendance.objects(student=student)
        assignments = Assignment.objects(student=student)
        
        # Generate chart data
        courses = list(set(g.course.course_name for g in grades))
        marks = [g.marks_obtained for g in grades]
        
        # Create plot
        plt.figure(figsize=(10, 6))
        plt.bar(courses, marks)
        plt.title(f'Performance Report - {student.first_name} {student.last_name}')
        plt.xlabel('Courses')
        plt.ylabel('Marks')
        plt.xticks(rotation=45)
        
        # Save to base64
        buf = io.BytesIO()
        plt.savefig(buf, format='png')
        buf.seek(0)
        chart_data = base64.b64encode(buf.read()).decode('utf-8')
        plt.close()
        
        report = {
            'student': student.to_dict(),
            'grades': [g.to_dict() for g in grades],
            'attendance': [a.to_dict() for a in attendance_records],
            'assignments': [a.to_dict() for a in assignments],
            'chart': f'data:image/png;base64,{chart_data}',
            'summary': {
                'total_courses': len(courses),
                'average_marks': np.mean(marks) if marks else 0,
                'total_assignments': len(assignments)
            }
        }
        
        return jsonify(report), 200
    except DoesNotExist:
        return jsonify({'error': 'Student not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ==================== AI RESOURCES ====================

@app.route('/api/ai-resources', methods=['GET'])
def ai_resources():
    """Return links to AI tools"""
    resources = [
        {
            'name': 'ChatGPT',
            'url': 'https://chat.openai.com/',
            'description': 'AI chatbot for conversation and research'
        },
        {
            'name': 'Claude',
            'url': 'https://claude.ai/',
            'description': 'AI assistant by Anthropic'
        },
        {
            'name': 'Gemini',
            'url': 'https://gemini.google.com/',
            'description': 'Google\'s AI model'
        },
        {
            'name': 'DeepSeek',
            'url': 'https://deepseek.com/',
            'description': 'Advanced AI research tool'
        }
    ]
    return jsonify(resources), 200


# ==================== ERROR HANDLERS ====================

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404


@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Server error'}), 500


# ==================== APP INITIALIZATION ====================

if __name__ == '__main__':
    print("=" * 60)
    print("Student Management System - MongoDB Edition")
    print("=" * 60)
    print(f"Database: {MONGO_URI}")
    print("API running on http://0.0.0.0:5000")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)
