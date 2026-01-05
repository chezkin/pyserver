"""
מודלי Pydantic ליוזר
"""
from pydantic import BaseModel, EmailStr
from typing import Optional


class UserBase(BaseModel):
    """מודל בסיס משותף ליוזר"""
    name: str
    email: EmailStr
    age: Optional[int] = None


class UserCreate(UserBase):
    """מודל ליצירת יוזר חדש"""
    pass


class UserUpdate(BaseModel):
    """מודל לעדכון יוזר"""
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    age: Optional[int] = None


class User(UserBase):
    """מודל מלא של יוזר להחזרה"""
    id: int

    class Config:
        from_attributes = True

