"""
API Routes ליוזרים
"""
from typing import List
from fastapi import APIRouter, status
from schemas.user import User, UserCreate, UserUpdate
from services.user_service import user_service

router = APIRouter(prefix="/users", tags=["users"])


@router.post("", response_model=User, status_code=status.HTTP_201_CREATED)
async def create_user(user_data: UserCreate) -> User:
    """יצירת יוזר חדש"""
    return user_service.create_user(user_data)


@router.get("", response_model=List[User])
async def get_all_users() -> List[User]:
    """קבלת כל היוזרים"""
    return user_service.get_all_users()


@router.get("/{user_id}", response_model=User)
async def get_user(user_id: int) -> User:
    """קבלת יוזר לפי ID"""
    return user_service.get_user(user_id)


@router.put("/{user_id}", response_model=User)
async def update_user(user_id: int, user_data: UserUpdate) -> User:
    """עדכון יוזר"""
    return user_service.update_user(user_id, user_data)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: int) -> None:
    """מחיקת יוזר"""
    user_service.delete_user(user_id)

