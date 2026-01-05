"""
GraphQL Schema עם Strawberry
"""
import strawberry
from strawberry.experimental.pydantic import type as pydantic_type
from typing import List, Optional
from services.user_service import user_service
from schemas.user import User


# שימוש ב-pydantic integration להמרה אוטומטית
@pydantic_type(model=User, all_fields=True)
class UserType:
    """Strawberry type ליוזר - מבוסס על סכמת Pydantic"""
    pass


@strawberry.type
class Query:
    """GraphQL Queries"""
    
    @strawberry.field
    def get_all_users(self) -> List[UserType]:
        """קבלת כל היוזרים"""
        users = user_service.get_all_users()
        return [UserType.from_pydantic(user) for user in users]
    
    @strawberry.field
    def get_user_by_id(self, user_id: int) -> Optional[UserType]:
        """קבלת יוזר לפי ID"""
        try:
            user = user_service.get_user(user_id)
            return UserType.from_pydantic(user)
        except Exception:
            return None


# יצירת GraphQL schema
schema = strawberry.Schema(query=Query)

