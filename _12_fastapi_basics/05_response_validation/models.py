"""
SQLModel 데이터베이스 모델 정의

SQLModel을 사용하여 데이터베이스 테이블과 매핑되는 모델들을 정의합니다.
SQLModel은 Pydantic과 SQLAlchemy를 통합한 현대적인 ORM 라이브러리입니다.
"""

from sqlmodel import SQLModel, Field
from typing import Optional

class User(SQLModel, table=True):
    """사용자 데이터베이스 모델
    
    SQLModel을 사용한 데이터베이스 테이블 모델입니다.
    Pydantic의 검증 기능과 SQLAlchemy의 ORM 기능을 모두 제공합니다.
    """
    __tablename__ = "users"
    
    id: Optional[int] = Field(default=None, primary_key=True, index=True)
    username: str = Field(max_length=50, unique=True, index=True, description="사용자명")
    email: Optional[str] = Field(default=None, max_length=100, unique=True, index=True, description="이메일 주소")
    password: str = Field(max_length=255, description="해시된 비밀번호")
    is_active: bool = Field(default=True, description="활성 상태")
    
    class Config:
        schema_extra = {
            "example": {
                "id": 1,
                "username": "testuser",
                "email": "test@example.com",
                "password": "hashed_password_here",
                "is_active": True
            }
        }
