from pydantic import BaseModel, EmailStr, Field
class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(
        min_length=8,
        max_length=64,  
        description="Password must be between 8 and 64 characters"
    )


class UserLogin(BaseModel):
    email: EmailStr
    password: str
