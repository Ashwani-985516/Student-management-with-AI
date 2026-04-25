import pandas as pd
import numpy as np
import joblib
import os

MODEL_PATH = 'performance_model.pkl'

MODEL_PATH = 'performance_model.pkl'

def prepare_training_data():
    """Prepare data for training the performance prediction model"""
    from app import Student, Grade, Attendance, Assignment  # Import here to avoid circular
    
    students = Student.objects()
    data = []

    for student in students:
        grades = Grade.objects(student=student)
        attendance_records = Attendance.objects(student=student)
        assignments = Assignment.objects(student=student)

        if not grades:
            continue

        avg_grade = np.mean([g.marks_obtained for g in grades])
        total_classes = len(attendance_records)
        present_days = len([a for a in attendance_records if a.status == 'present'])
        attendance_pct = (present_days / total_classes * 100) if total_classes > 0 else 0

        avg_assignment = np.mean([a.marks_obtained for a in assignments]) if assignments else 0

        # Assume final grade is the average grade for simplicity
        final_grade = avg_grade

        data.append({
            'avg_grade': avg_grade,
            'attendance_pct': attendance_pct,
            'avg_assignment': avg_assignment,
            'final_grade': final_grade
        })

    return pd.DataFrame(data)

def train_model():
    """Train the performance prediction model"""
    from sklearn.model_selection import train_test_split
    from sklearn.linear_model import LinearRegression
    from sklearn.metrics import mean_squared_error
    
    df = prepare_training_data()
    if df.empty:
        return False

    X = df[['avg_grade', 'attendance_pct', 'avg_assignment']]
    y = df['final_grade']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = LinearRegression()
    model.fit(X_train, y_train)

    # Save the model
    joblib.dump(model, MODEL_PATH)

    # Evaluate
    predictions = model.predict(X_test)
    mse = mean_squared_error(y_test, predictions)
    print(f"Model trained. MSE: {mse}")

    return True

def predict_performance(avg_grade, attendance_pct, avg_assignment):
    """Predict final performance"""
    if not os.path.exists(MODEL_PATH):
        train_model()

    model = joblib.load(MODEL_PATH)
    input_data = pd.DataFrame([[avg_grade, attendance_pct, avg_assignment]],
                              columns=['avg_grade', 'attendance_pct', 'avg_assignment'])
    prediction = model.predict(input_data)[0]
    return prediction

def generate_recommendations(predicted_grade, current_avg, attendance_pct):
    """Generate personalized recommendations"""
    recommendations = []

    if predicted_grade < 60:
        recommendations.append("Focus on improving grades through additional study sessions.")
    if attendance_pct < 75:
        recommendations.append("Increase attendance to at least 75% for better understanding.")
    if current_avg < 70:
        recommendations.append("Seek tutoring or extra help in weak subjects.")

    if not recommendations:
        recommendations.append("Keep up the good work! Maintain current performance.")

    return recommendations