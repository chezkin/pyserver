"""
Mock Repository ליוזרים - שכבת גישה לנתונים
"""
from typing import List, Optional
from schemas.user import User, UserCreate, UserUpdate


class UserRepository:
    """Mock repository ליוזרים - משתמש בזיכרון במקום database"""
    
    def __init__(self):
        self._users: List[User] = []
        self._next_id = 1
    
    def create(self, user_data: UserCreate) -> User:
        """יצירת יוזר חדש"""
        new_user = User(
            id=self._next_id,
            name=user_data.name,
            email=user_data.email,
            age=user_data.age
        )
        self._users.append(new_user)
        self._next_id += 1
        return new_user
    
    def get_by_id(self, user_id: int) -> Optional[User]:
        """קבלת יוזר לפי ID"""
        for user in self._users:
            if user.id == user_id:
                return user
        return None
    
    def get_all(self) -> List[User]:
        """קבלת כל היוזרים"""
        return self._users.copy()
    
    def update(self, user_id: int, user_data: UserUpdate) -> Optional[User]:
        """עדכון יוזר"""
        for i, user in enumerate(self._users):
            if user.id == user_id:
                update_data = user_data.model_dump(exclude_unset=True)
                updated_user = user.model_copy(update=update_data)
                self._users[i] = updated_user
                return updated_user
        return None
    
    def delete(self, user_id: int) -> bool:
        """מחיקת יוזר"""
        for i, user in enumerate(self._users):
            if user.id == user_id:
                self._users.pop(i)
                return True
        return False


# Singleton instance
user_repository = UserRepository()

