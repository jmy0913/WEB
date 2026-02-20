from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import datetime

# Question과 User의 투표 관계를 위한 중간 테이블 (Link 테이블)
class QuestionVote(SQLModel, table=True):
    __tablename__ = "qna_question_voter"
    
    question_id: int = Field(foreign_key="qna_question.id", primary_key=True)
    user_id: int = Field(foreign_key="auth_user.id", primary_key=True)

# Answer와 User의 투표 관계를 위한 중간 테이블 (Link 테이블)
class AnswerVote(SQLModel, table=True):
    __tablename__ = "qna_answer_voter"
    
    answer_id: int = Field(foreign_key="qna_answer.id", primary_key=True)
    user_id: int = Field(foreign_key="auth_user.id", primary_key=True)

# User 모델 
class User(SQLModel, table=True):
    __tablename__ = "auth_user"  # Django의 기본 User 테이블명 사용
    
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(max_length=150, unique=True, index=True)
    email: Optional[str] = Field(default=None, max_length=254)
    first_name: Optional[str] = Field(default="", max_length=150)
    last_name: Optional[str] = Field(default="", max_length=150)
    is_active: bool = Field(default=True)
    is_staff: bool = Field(default=False)
    is_superuser: bool = Field(default=False)
    date_joined: datetime = Field(default_factory=datetime.now)
    last_login: Optional[datetime] = Field(default=None)
    password: str = Field(max_length=128)  # 해시된 패스워드
    
    # 관계 설정 - 작성한 질문과 답변
    questions: List["Question"] = Relationship(back_populates="author")
    answers: List["Answer"] = Relationship(back_populates="author")
    
    # 다대다 관계 - 투표한 질문과 답변
    voted_questions: List["Question"] = Relationship(
        back_populates="voters", 
        link_model=QuestionVote
    )
    voted_answers: List["Answer"] = Relationship(
        back_populates="voters", 
        link_model=AnswerVote
    )

# Question 모델
class Question(SQLModel, table=True):
    __tablename__ = "qna_question"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    subject: str = Field(max_length=200)
    content: str
    created_at: datetime = Field(default_factory=datetime.now)
    modified_at: Optional[datetime] = Field(default=None)
    
    # 외래 키
    author_id: int = Field(foreign_key="auth_user.id")
    
    # 관계 설정
    author: User = Relationship(back_populates="questions")
    answers: List["Answer"] = Relationship(back_populates="question")
    
    # 다대다 관계 - 이 질문에 투표한 사용자들
    voters: List[User] = Relationship(
        back_populates="voted_questions", 
        link_model=QuestionVote
    )

# Answer 모델
class Answer(SQLModel, table=True):
    __tablename__ = "qna_answer"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    content: str
    created_at: datetime = Field(default_factory=datetime.now)
    modified_at: Optional[datetime] = Field(default=None)
    
    # 외래 키
    question_id: int = Field(foreign_key="qna_question.id")
    author_id: int = Field(foreign_key="auth_user.id")
    
    # 관계 설정
    question: Question = Relationship(back_populates="answers")
    author: User = Relationship(back_populates="answers")
    
    # 다대다 관계 - 이 답변에 투표한 사용자들
    voters: List[User] = Relationship(
        back_populates="voted_answers", 
        link_model=AnswerVote
    )
