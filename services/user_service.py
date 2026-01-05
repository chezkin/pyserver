"""
שכבת לוגיקה עסקית ליוזרים
"""
from typing import List, Optional
from fastapi import HTTPException, status
from schemas.user import User, UserCreate, UserUpdate
from DAL.user_repository import user_repository


class UserService:
    """Service layer ליוזרים"""
    
    def __init__(self, repository):
        self.repository = repository
    
    def create_user(self, user_data: UserCreate) -> User:
        """יצירת יוזר חדש"""
        # בדיקה אם email כבר קיים
        existing_users = self.repository.get_all()
        for user in existing_users:
            if user.email == user_data.email:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Email already exists"
                )
        return self.repository.create(user_data)
    
    def get_user(self, user_id: int) -> User:
        """קבלת יוזר לפי ID"""
        user = self.repository.get_by_id(user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with id {user_id} not found"
            )
        return user
    
    def get_all_users(self) -> List[User]:
        """קבלת כל היוזרים"""
        return self.repository.get_all()
    
    def update_user(self, user_id: int, user_data: UserUpdate) -> User:
        """עדכון יוזר"""
        # בדיקה אם יוזר קיים
        existing_user = self.repository.get_by_id(user_id)
        if not existing_user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with id {user_id} not found"
            )
        
        # בדיקה אם email חדש כבר קיים (אם הועבר)
        if user_data.email:
            all_users = self.repository.get_all()
            for user in all_users:
                if user.email == user_data.email and user.id != user_id:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail="Email already exists"
                    )
        
        updated_user = self.repository.update(user_id, user_data)
        if not updated_user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with id {user_id} not found"
            )
        return updated_user
    
    def delete_user(self, user_id: int) -> None:
        """מחיקת יוזר"""
        success = self.repository.delete(user_id)
        if not success:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with id {user_id} not found"
            )


# Singleton instance
user_service = UserService(user_repository)

