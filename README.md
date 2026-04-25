# AI-Powered EduManage System

A comprehensive educational management platform with AI-driven analytics, personalized learning recommendations, and integrated research tools for both teachers and students.

## Features

✨ **Core Features:**
- **Dual Role Authentication**: Separate portals for teachers and students
- **Student Management**: Complete CRUD operations for student data
- **Course Management**: Manage courses, instructors, and semesters
- **Grade & Attendance Tracking**: Record and analyze academic performance
- **Assignment Management**: Create and track student assignments
- **Project Submissions**: Support for various submission formats (links, PDFs, PPTs)
- **Resource Sharing**: Upload and share educational materials
- **Academic Calendar**: Schedule exams, deadlines, and events

🚀 **AI-Powered Features:**
- **Performance Prediction**: ML models predict final exam performance
- **Personalized Recommendations**: Actionable advice based on individual patterns
- **Intelligent Notifications**: Automated alerts for important updates
- **Visual Reports**: Charts and analytics for performance insights
- **AI Research Tools**: Integrated access to ChatGPT, Claude, Gemini, DeepSeek

## Technology Stack

- **Backend**: Flask (Python) with JWT Authentication
- **Database**: MongoDB with MongoEngine ORM
- **AI/ML**: Scikit-learn for predictive analytics, Matplotlib for visualizations
- **Frontend**: HTML/CSS/JavaScript with Tailwind CSS
- **Security**: Password hashing, JWT tokens, role-based access control

## Installation

### Prerequisites
- Python 3.8 or higher
- MongoDB (running locally or cloud instance)
- pip (Python package manager)

### Setup Instructions

1. **Clone the repository** (already done)
   ```bash
   cd "Student Management System"
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   source venv/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables** (optional)
   Create a `.env` file with:
   ```
   MONGO_URI=mongodb://localhost:27017/student_management
   JWT_SECRET_KEY=your-secret-key-change-in-production
   ```

5. **Initialize the database with sample data**
   ```bash
   python seed_data.py
   ```

6. **Run the application**
   ```bash
   python app.py
   ```

The application will be running on `http://localhost:5000`

## Usage

### For Teachers
- **Login**: Use teacher credentials (e.g., sharma.verma@university.edu / teacher123)
- **Dashboard**: Access student analytics, update records, create assignments
- **Reports**: Generate visual performance reports
- **Calendar**: Manage academic events and deadlines
- **Resources**: Upload study materials and AI tools

### For Students
- **Login**: Use student credentials (e.g., raj.kumar@example.com / password123)
- **Dashboard**: View performance, attendance, assignments
- **Notifications**: Receive alerts for new assignments, marks, events
- **Projects**: Submit work in various formats
- **AI Tools**: Access integrated research assistants

## API Endpoints

### Authentication
- `POST /api/auth/register/student` - Register new student
- `POST /api/auth/register/teacher` - Register new teacher
- `POST /api/auth/login` - User login
- `GET /api/auth/me` - Get current user info

### Core Data
- `GET/POST /api/students` - Student management
- `GET/POST /api/courses` - Course management
- `GET/POST /api/grades` - Grade management
- `GET/POST /api/attendance` - Attendance tracking
- `GET/POST /api/assignments` - Assignment management

### AI Features
- `GET /api/analytics/student/<id>` - AI-powered student analytics
- `POST /api/train-model` - Retrain AI model
- `GET /api/ai-resources` - Access AI research tools

### Advanced Features
- `GET/POST /api/notifications` - Notification system
- `GET/POST /api/projects` - Project submissions
- `GET/POST /api/resources` - Educational resources
- `GET/POST /api/calendar` - Academic calendar
- `GET /api/reports/student/<id>` - Generate visual reports

## Sample Credentials

### Teachers
- Email: `sharma.verma@university.edu`
- Password: `teacher123`

### Students
- Email: `raj.kumar@example.com`
- Password: `password123`
- Email: `priya.singh@example.com`
- Password: `password123`

## AI Model Details

The system uses Linear Regression trained on:
- Current grade averages
- Attendance percentages
- Assignment scores

**Retraining**: Run `POST /api/train-model` after adding new data for improved accuracy.

## Project Structure

```
edumanage/
├── app.py                 # Main Flask application
├── ai_model.py           # ML prediction models
├── seed_data.py          # Database initialization
├── requirements.txt      # Python dependencies
├── templates/            # HTML templates
│   ├── login.html
│   ├── teacher_dashboard.html
│   ├── student_dashboard.html
│   └── ai_tools.html
├── performance_model.pkl # Trained ML model
├── .env                  # Environment variables
└── README.md            # Documentation
```

## Security Features

- **Password Hashing**: Secure password storage
- **JWT Authentication**: Token-based session management
- **Role-Based Access**: Separate permissions for teachers/students
- **Input Validation**: Data sanitization and validation

## Future Enhancements

- Real-time notifications via WebSocket
- Advanced ML models for better predictions
- Mobile app development
- Integration with learning management systems
- Advanced analytics dashboard

---

**Built with ❤️ for educational excellence**

## API Endpoints

### Students

**Get all students**
```bash
GET http://localhost:5000/api/students
```

**Create a new student**
```bash
POST http://localhost:5000/api/students
Content-Type: application/json

{
  "roll_number": "STU004",
  "first_name": "John",
  "last_name": "Doe",
  "email": "john@example.com",
  "phone": "9876543213",
  "dob": "2003-01-15",
  "address": "123 Test St",
  "enrollment_date": "2024-01-01",
  "status": "active"
}
```

**Get student details**
```bash
GET http://localhost:5000/api/students/<student_id>
```

**Update student**
```bash
PUT http://localhost:5000/api/students/<student_id>
Content-Type: application/json

{
  "first_name": "Jane",
  "email": "jane@example.com"
}
```

**Delete student**
```bash
DELETE http://localhost:5000/api/students/<student_id>
```

### Courses

**Get all courses**
```bash
GET http://localhost:5000/api/courses
```

**Create a new course**
```bash
POST http://localhost:5000/api/courses
Content-Type: application/json

{
  "course_code": "CS301",
  "course_name": "Advanced Programming",
  "description": "Learn advanced programming concepts",
  "credits": 4,
  "instructor": "Prof. Singh",
  "semester": "Spring 2026"
}
```

### Grades

**Get all grades**
```bash
GET http://localhost:5000/api/grades
```

**Record a grade**
```bash
POST http://localhost:5000/api/grades
Content-Type: application/json

{
  "student_id": 1,
  "course_id": 1,
  "marks_obtained": 85,
  "total_marks": 100
}
```

### Assignments

**Get all assignments**
```bash
GET http://localhost:5000/api/assignments
```

**Record an assignment**
```bash
POST http://localhost:5000/api/assignments
Content-Type: application/json

{
  "student_id": "69ecfbb17ca0d442b16ea2ec",
  "course_id": "69ecfbb17ca0d442b16ea2ed",
  "assignment_name": "Final Project",
  "marks_obtained": 95,
  "total_marks": 100
}
```

### AI Analytics

**Get AI-powered student analytics and predictions**
```bash
GET http://localhost:5000/api/analytics/student/<student_id>
```

Response Example:
```json
{
  "student": {
    "id": "69ecfbb17ca0d442b16ea2ec",
    "roll_number": "STU001",
    "first_name": "Raj",
    "last_name": "Kumar",
    "email": "raj.kumar@example.com",
    "enrollment_date": "2022-01-01",
    "status": "active"
  },
  "current_average_marks": 91.67,
  "predicted_final_performance": 91.48,
  "performance_level": "Excellent",
  "attendance_percentage": 65.0,
  "average_assignment_score": 87.5,
  "total_courses": 3,
  "recommendations": [
    "Increase attendance to at least 75% for better understanding."
  ],
  "insight": "Raj is predicted to achieve 91.5% in final exams. Increase attendance to at least 75% for better understanding."
}
```

**Train the AI model** (Admin endpoint)
```bash
POST http://localhost:5000/api/train-model
```

Response:
```json
{
  "message": "Model trained successfully"
}
```

## Database Schema

### Students Table
- `id`: Primary key
- `roll_number`: Unique student identifier
- `first_name`, `last_name`: Student name
- `email`: Unique email address
- `phone`: Contact number
- `dob`: Date of birth
- `address`: Student address
- `enrollment_date`: When student enrolled
- `status`: active/inactive/graduated

### Courses Table
- `id`: Primary key
- `course_code`: Unique course code
- `course_name`: Full course name
- `description`: Course description
- `credits`: Course credit hours
- `instructor`: Instructor name
- `semester`: Academic semester

### Grades Table
- `id`: Primary key
- `student_id`: Foreign key to students
- `course_id`: Foreign key to courses
- `marks_obtained`: Marks scored
- `total_marks`: Total marks possible
- `grade`: Letter grade (A, B, C, D, F)
- `date_recorded`: When grade was recorded

### Attendance Table
- `id`: Primary key
- `student_id`: Foreign key to students
- `course_id`: Foreign key to courses
- `attendance_date`: Date of attendance
- `status`: present/absent/leave

### Assignments Table
- `id`: Primary key
- `student_id`: Foreign key to students
- `course_id`: Foreign key to courses
- `assignment_name`: Name of the assignment
- `marks_obtained`: Marks scored
- `total_marks`: Total marks possible
- `submission_date`: When assignment was submitted

## AI Features

### Performance Prediction
The system uses machine learning (Linear Regression) to predict final exam performance based on:
- Current average grades
- Attendance percentage
- Assignment scores

### Personalized Recommendations
Based on predictions and current data, the system provides actionable recommendations such as:
- Improving attendance
- Seeking additional tutoring
- Focusing on weak subjects

### Grading System
- Automatic grade calculation based on marks
- A: 90-100 | B: 80-89 | C: 70-79 | D: 60-69 | F: Below 60

## Project Structure

```
student-management/
├── app.py              # Main Flask application with API endpoints
├── ai_model.py         # Machine learning model for predictions
├── config.py           # Configuration settings
├── seed_data.py        # Sample data initialization
├── requirements.txt    # Python dependencies
├── performance_model.pkl # Trained ML model (created after training)
├── .env               # Environment variables
├── README.md          # Project documentation
└── student_management.db  # SQLite database (created after running app)
```

## Development

### Running the Application
```bash
python app.py
```

### Running Tests
```bash
# Create test cases in a test_app.py file
python -m pytest test_app.py
```

### Debugging
Set `FLASK_DEBUG=True` in `.env` file for auto-reload and better error messages.

## Future Enhancements

- [ ] Advanced ML-based student performance prediction
- [ ] Automated alerts for low-performing students
- [ ] Integration with email notifications
- [ ] Frontend dashboard with charts and visualizations
- [ ] Mobile app for student portal
- [ ] Exam scheduling and management
- [ ] Report generation in PDF format
- [ ] User authentication and role-based access control

## API Testing

You can test the API using:
- **Postman**: https://www.postman.com/
- **cURL**: Command-line tool
- **Thunder Client**: VS Code extension
- **REST Client**: VS Code extension

## Troubleshooting

### Port 5000 already in use
```bash
# Use a different port by modifying app.py
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Database errors
```bash
# Reset the database
rm student_management.db
python seed_data.py
```

### Module not found errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

## License

This project is open source and available for educational purposes.

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## Support

For issues and questions, please create an issue in the GitHub repository.

---

**Created**: April 2026  
**Version**: 1.0.0

