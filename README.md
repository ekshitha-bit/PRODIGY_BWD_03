# JWT Authentication & Authorization using Flask

## 📌 Description
This project implements JWT-based authentication and role-based authorization using Flask.

## 🚀 Features
- User Registration
- User Login
- Password Hashing using bcrypt
- JWT Token Authentication
- Protected Routes
- Role-Based Access Control (Admin/User)

## 🛠️ Technologies Used
- Python
- Flask
- Flask-JWT-Extended
- SQLite
- bcrypt

## 📸 Screenshots

### Register API
![Register](screenshots/register.png)

### Login API
![Login](screenshots/login.png)

### Profile API
![Profile](screenshots/profile.png)

### Admin API
![Admin](screenshots/admin.png)

## ▶️ How to Run
1. Install dependencies:
   pip install flask flask-jwt-extended bcrypt

2. Run the app:
   python app.py

3. Use Postman to test APIs

## 🔐 API Endpoints
- POST /register
- POST /login
- GET /profile (Protected)
- GET /admin (Admin only)

## 👤 Author
Ekshithaa Devi BS