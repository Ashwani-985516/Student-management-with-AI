# MongoDB Setup Guide

## Installation Options

### Option 1: MongoDB Local Installation (Windows)

**Download and Install:**
1. Go to https://www.mongodb.com/try/download/community
2. Select Windows as OS, download the latest version
3. Run the installer
4. Choose "Complete" installation
5. Choose "Run MongoDB as a Windows Service"
6. Installation will complete

**Start MongoDB:**
```bash
# MongoDB should start automatically as a service
# To verify it's running, check Windows Services:
# Services → MongoDB Server
```

**Connect:**
```bash
# Default connection string:
mongodb://localhost:27017/student_management
```

---

### Option 2: MongoDB Atlas (Cloud - Recommended for Easy Setup)

1. Go to https://www.mongodb.com/cloud/atlas
2. Create a free account
3. Create a new cluster (M0 tier is free)
4. Get your connection string
5. Update `.env` file:

```env
MONGO_URI=mongodb+srv://username:password@cluster0.mongodb.net/student_management?retryWrites=true&w=majority
```

---

### Option 3: Docker (If Docker is installed)

```bash
docker run -d -p 27017:27017 --name mongodb mongo:latest
```

---

## Verify MongoDB is Running

```bash
# Test connection with Python
python -c "from pymongo import MongoClient; MongoClient('mongodb://localhost:27017').admin.command('ping')"
```

If you see `{'ok': 1.0}`, MongoDB is running!

---

## Environment Configuration

Your `.env` file is already configured:

```env
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your-secret-key-here
MONGO_URI=mongodb://localhost:27017/student_management
```

---

## Next Steps

1. **Ensure MongoDB is running** (follow one of the installation options above)
2. **Install Python packages**: `pip install -r requirements.txt`
3. **Seed sample data**: `python seed_data.py`
4. **Run the app**: `python app.py`
5. **Test API**: `http://localhost:5000/api/students`

---

## Quick Test

```bash
# After MongoDB is running and app is started:
python -c "import requests; r = requests.get('http://localhost:5000/api/students'); print(r.json())"
```

---

## Troubleshooting

**Error: No module named 'mongoengine'**
```bash
pip install mongoengine pymongo
```

**Error: Connection refused (MongoDB not running)**
```bash
# Windows: Start MongoDB service from Services
# Linux/Mac: brew services start mongodb-community
# Docker: docker start mongodb
```

**Error: No such module 'student_management'**
```bash
# Create the database by running the app first:
python app.py
```

---

## MongoDB Tools (Optional)

- **MongoDB Compass**: GUI tool to view databases
  - Download: https://www.mongodb.com/products/compass
  - Default connection: mongodb://localhost:27017

- **MongoDB Shell**: Command-line tool
  - Download: https://www.mongodb.com/try/download/shell
  - Connect: `mongosh`

---

**Status**: Ready to use MongoDB with Student Management System!
