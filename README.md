# Decode Labs Backend Project 3

## Overview

This project is the third backend project completed during the Decode Labs Backend Internship. The main objective of this project is to implement user authentication using FastAPI while following basic security practices.

The application allows users to register with a unique email, securely stores hashed passwords in the database, generates JWT tokens after successful login, and protects private routes using token-based authentication.

---

## Features

- User Registration
- Secure Password Hashing using bcrypt
- Duplicate Email Validation
- User Login
- JWT Token Generation
- Protected Route Authentication
- SQLite Database Integration
- SQLAlchemy ORM
- Request Validation using Pydantic Schemas

---

## Technologies Used

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Passlib (bcrypt)
- Python-JOSE (JWT)
- Uvicorn

---

## Project Structure

```text
DecodeLabs-Backend-Project-3
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── auth.py
├── requirements.txt
├── database.db
├── README.md
```

---

## API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | /register | Register a new user |
| POST | /login | Login and receive a JWT access token |
| GET | /profile | Access a protected route using a valid JWT token |

---

## Authentication Flow

1. A user registers with a username, email, and password.
2. The password is hashed before being stored in the SQLite database.
3. The user logs in using a valid email and password.
4. After successful authentication, the API returns a JWT access token.
5. The token is used to access protected routes.

---

## Learning Objectives

This project helped me understand:

- FastAPI Authentication
- Password Hashing
- JWT Authentication
- Protected Routes
- SQLAlchemy ORM
- SQLite Database
- Pydantic Validation
- Dependency Injection with FastAPI

---

## Author

**Abdul Haseeb Khattak**

Backend Developer Intern at Decode Labs
