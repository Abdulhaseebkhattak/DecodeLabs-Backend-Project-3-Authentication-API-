from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

import models
import schemas
import auth

from database import engine, get_db

app = FastAPI()

# Create Database Tables

models.Base.metadata.create_all(bind=engine)


# Home Route

@app.get("/")
def home():
    return {
        "message": "Welcome to Decode Labs Authentication API"
    }


# Register User

@app.post("/register", response_model=schemas.UserResponse)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):

    print("=" * 50)
    print("Register API Called")
    print(user)
    print("Username:", user.username)
    print("Email:", user.email)
    print("Password:", user.password)
    print("Type:", type(user.password))
    print("Length:", len(user.password))
    print("=" * 50)

    # Check duplicate email

    existing_user = db.query(models.User).filter(
        models.User.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    # Hash Password

    hashed_password = auth.get_password_hash(user.password)

    # Create User
    
    new_user = models.User(
        username=user.username,
        email=user.email,
        password=hashed_password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user






# HTTP Bearer Security


security = HTTPBearer()



# Login User


@app.post("/login")
def login(user: schemas.UserLogin, db: Session = Depends(get_db)):

    # Check if user exists

    db_user = db.query(models.User).filter(
        models.User.email == user.email
    ).first()

    if not db_user:
        raise HTTPException(
            status_code=400,
            detail="Invalid email or password"
        )

    # Verify Password

    if not auth.verify_password(
        user.password,
        db_user.password
    ):
        raise HTTPException(
            status_code=400,
            detail="Invalid email or password"
        )

    # Generate JWT Token

    access_token = auth.create_access_token(
        data={"sub": db_user.email}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }



# Protected Route


@app.get("/profile")
def profile(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):

    email = auth.verify_token(
        credentials.credentials
    )

    return {
        "message": "Protected Route Access Granted",
        "email": email
    }