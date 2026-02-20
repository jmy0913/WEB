from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import List
from datetime import datetime

from database import get_session
from models import Question, User
from schemas import QuestionCreate, QuestionRead, QuestionUpdate, QuestionReadWithAuthor

router = APIRouter(prefix="/api/questions", tags=["questions"])

@router.get("/", response_model=List[QuestionReadWithAuthor])
def get_questions(
    skip: int = 0,
    limit: int = 100,
    session: Session = Depends(get_session)
):
    """모든 질문 조회"""
    statement = select(Question).offset(skip).limit(limit)
    questions = session.exec(statement).all()
    
    # 작성자 정보 포함하여 반환
    result = []
    for question in questions:
        author_statement = select(User).where(User.id == question.author_id)
        author = session.exec(author_statement).first()
        question_dict = question.dict()
        question_dict["author"] = author
        result.append(question_dict)
    
    return result

@router.get("/{question_id}", response_model=QuestionReadWithAuthor)
def get_question(question_id: int, session: Session = Depends(get_session)):
    """특정 질문 조회"""
    statement = select(Question).where(Question.id == question_id)
    question = session.exec(statement).first()
    
    if not question:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Question not found"
        )
    
    # 작성자 정보 포함
    author_statement = select(User).where(User.id == question.author_id)
    author = session.exec(author_statement).first()
    
    question_dict = question.dict()
    question_dict["author"] = author
    
    return question_dict

@router.post("/", response_model=QuestionRead, status_code=status.HTTP_201_CREATED)
def create_question(
    question_data: QuestionCreate,
    author_id: int = 1,  # 임시로 기본 사용자 ID 사용 (인증 구현 시 변경)
    session: Session = Depends(get_session)
):
    """새 질문 생성"""
    # 작성자 존재 확인
    author_statement = select(User).where(User.id == author_id)
    author = session.exec(author_statement).first()
    
    if not author:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Author not found"
        )
    
    question = Question(
        subject=question_data.subject,
        content=question_data.content,
        author_id=author_id,
        created_at=datetime.now()
    )
    
    session.add(question)
    session.commit()
    session.refresh(question)
    
    return question

@router.put("/{question_id}", response_model=QuestionRead)
def update_question(
    question_id: int,
    question_update: QuestionUpdate,
    session: Session = Depends(get_session)
):
    """질문 수정"""
    statement = select(Question).where(Question.id == question_id)
    question = session.exec(statement).first()
    
    if not question:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Question not found"
        )
    
    question_data = question_update.dict(exclude_unset=True)
    for field, value in question_data.items():
        setattr(question, field, value)
    
    question.modified_at = datetime.now()
    
    session.add(question)
    session.commit()
    session.refresh(question)
    
    return question

@router.delete("/{question_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_question(question_id: int, session: Session = Depends(get_session)):
    """질문 삭제"""
    statement = select(Question).where(Question.id == question_id)
    question = session.exec(statement).first()
    
    if not question:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Question not found"
        )
    
    session.delete(question)
    session.commit()
