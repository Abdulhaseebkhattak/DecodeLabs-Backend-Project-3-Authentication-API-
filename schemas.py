from pydantic import BaseModel, EmailStr


# Register Schema

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str


# Login Schema

class UserLogin(BaseModel):
    email: EmailStr
    password: str



# Response Schema

class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr

    class Config:
        from_attributes = True