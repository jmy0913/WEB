from sqlmodel import SQLModel
from typing import Optional, TYPE_CHECKING
from datetime import datetime


# TYPE_CHECKING은 typing 모듈에서 제공 상수
# 런타임에는 False이지만, 타입 체커(mypy, pyright 등)가 실행될 때는 True로 처리

if TYPE_CHECKING:
    from models import User

# Question 관련 스키마
class QuestionBase(SQLModel):
    """질문 기본 스키마"""
    subject: str
    content: str

class QuestionCreate(QuestionBase):
    """질문 생성 스키마"""
    pass

class QuestionUpdate(SQLModel):
    """질문 수정 스키마"""
    subject: Optional[str] = None
    content: Optional[str] = None

class QuestionRead(QuestionBase):
    """질문 조회 스키마"""
    id: int
    created_at: datetime
    modified_at: Optional[datetime] = None
    author_id: Optional[int] = None
    
    class Config:
        from_attributes = True

class QuestionReadWithAuthor(QuestionRead):
    """작성자 정보를 포함한 질문 조회 스키마"""
    author: Optional["UserRead"] = None

# Answer 관련 스키마
class AnswerBase(SQLModel):
    """답변 기본 스키마"""
    content: str

class AnswerCreate(AnswerBase):
    """답변 생성 스키마"""
    question_id: int

class AnswerUpdate(SQLModel):
    """답변 수정 스키마"""
    content: Optional[str] = None

class AnswerRead(AnswerBase):
    """답변 조회 스키마"""
    id: int
    created_at: datetime
    modified_at: Optional[datetime] = None
    question_id: int
    author_id: Optional[int] = None
    
    class Config:
        from_attributes = True

class AnswerReadWithAuthor(AnswerRead):
    """작성자 정보를 포함한 답변 조회 스키마"""
    author: Optional["UserRead"] = None

# User 관련 스키마
class UserBase(SQLModel):
    """사용자 기본 스키마"""
    username: str
    email: Optional[str] = None
    first_name: Optional[str] = ""
    last_name: Optional[str] = ""

class UserCreate(UserBase):
    """사용자 생성 스키마"""
    password: str

class UserRead(UserBase):
    """사용자 조회 스키마"""
    id: int
    is_active: bool
    date_joined: datetime
    
    class Config:
        from_attributes = True

# Forward reference 해결을 위한 모델 재빌드
QuestionReadWithAuthor.model_rebuild()
AnswerReadWithAuthor.model_rebuild()
