# 🎓 Student Management System (Django + REST API)

## 📌 Overview

This project is a **Student Management System** built using **Django** and **Django REST Framework**.
It supports both **web-based CRUD operations** and **REST API endpoints**, along with **user authentication (session-based login system)**.

---

## 🚀 Features

### 🔐 Authentication (Session-Based)

* User Registration
* User Login
* User Logout
* Protected pages (only logged-in users can access)

---

### 📊 Student Management (CRUD - UI)

* Add new student
* View all students
* Update student details
* Delete student

---

### 🌐 REST API (Django REST Framework)

* `GET /api/students/` → Get all students
* `POST /api/students/` → Create student
* `GET /api/students/<id>/` → Get single student
* `PUT /api/students/<id>/` → Update student
* `PATCH /api/students/<id>/` → Partial update
* `DELETE /api/students/<id>/` → Delete student

---

## 🧠 Technologies Used

* Python
* Django
* Django REST Framework
* SQLite (default Django database)
* HTML, CSS, Bootstrap

---

## 📂 Project Structure

```
crud/
│
├── crudapp/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── serializers.py
│
├── templates/
│   ├── index.html
│   ├── update.html
│   ├── login.html
│   ├── register.html
│
├── db.sqlite3
├── manage.py
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```
git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
cd YOUR_REPO
```

### 2️⃣ Create virtual environment (optional)

```
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3️⃣ Install dependencies

```
pip install django djangorestframework
```

### 4️⃣ Run migrations

```
python manage.py migrate
```

### 5️⃣ Create superuser

```
python manage.py createsuperuser
```

### 6️⃣ Run server

```
python manage.py runserver
```

---

## 🔑 Usage

### 🌐 Web App

* Open: `http://127.0.0.1:8000/`
* Register → Login → Manage students

---

### 🔌 API

* Open: `http://127.0.0.1:8000/api/students/`
* Use DRF interface to test API

---

## 📈 Future Improvements

* Token / JWT Authentication
* Search & Filtering
* Pagination
* Deployment (Render / Railway / AWS)

---

Avin Augustine
MCA Fresher | Python Django Developer

* Developed as part of learning Django and REST API concepts
