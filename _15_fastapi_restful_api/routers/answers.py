from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import List
from datetime import datetime

from database import get_session
from models import Answer, User, Question
from schemas import AnswerCreate, AnswerRead, AnswerUpdate, AnswerReadWithAuthor

router = APIRouter(prefix="/api/answers", tags=["answers"])

@router.get("/", response_model=List[AnswerReadWithAuthor])
def get_answers(
    skip: int = 0,
    limit: int = 100,
    session: Session = Depends(get_session)
):
    """모든 답변 조회"""
    statement = select(Answer).offset(skip).limit(limit)
    answers = session.exec(statement).all()
    
    # 작성자 정보 포함하여 반환
    result = []
    for answer in answers:
        author_statement = select(User).where(User.id == answer.author_id)
        author = session.exec(author_statement).first()
        answer_dict = answer.dict()
        answer_dict["author"] = author
        result.append(answer_dict)
    
    return result

@router.get("/{answer_id}", response_model=AnswerReadWithAuthor)
def get_answer(answer_id: int, session: Session = Depends(get_session)):
    """특정 답변 조회"""
    statement = select(Answer).where(Answer.id == answer_id)
    answer = session.exec(statement).first()
    
    if not answer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Answer not found"
        )
    
    # 작성자 정보 포함
    author_statement = select(User).where(User.id == answer.author_id)
    author = session.exec(author_statement).first()
    
    answer_dict = answer.dict()
    answer_dict["author"] = author
    
    return answer_dict

@router.get("/question/{question_id}", response_model=List[AnswerReadWithAuthor])
def get_answers_by_question(
    question_id: int,
    session: Session = Depends(get_session)
):
    """특정 질문의 모든 답변 조회"""
    # 질문 존재 확인
    question_statement = select(Question).where(Question.id == question_id)
    question = session.exec(question_statement).first()
    
    if not question:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Question not found"
        )
    
    statement = select(Answer).where(Answer.question_id == question_id)
    answers = session.exec(statement).all()
    
    # 작성자 정보 포함하여 반환
    result = []
    for answer in answers:
        author_statement = select(User).where(User.id == answer.author_id)
        author = session.exec(author_statement).first()
        answer_dict = answer.dict()
        answer_dict["author"] = author
        result.append(answer_dict)
    
    return result

@router.post("/", response_model=AnswerRead, status_code=status.HTTP_201_CREATED)
def create_answer(
    answer_data: AnswerCreate,
    author_id: int = 1,  # 임시로 기본 사용자 ID 사용 (인증 구현 시 변경)
    session: Session = Depends(get_session)
):
    """새 답변 생성"""
    # 질문 존재 확인
    question_statement = select(Question).where(Question.id == answer_data.question_id)
    question = session.exec(question_statement).first()
    
    if not question:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Question not found"
        )
    
    # 작성자 존재 확인
    author_statement = select(User).where(User.id == author_id)
    author = session.exec(author_statement).first()
    
    if not author:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Author not found"
        )
    
    answer = Answer(
        content=answer_data.content,
        question_id=answer_data.question_id,
        author_id=author_id,
        created_at=datetime.now()
    )
    
    session.add(answer)
    session.commit()
    session.refresh(answer)
    
    return answer

@router.put("/{answer_id}", response_model=AnswerRead)
def update_answer(
    answer_id: int,
    answer_update: AnswerUpdate,
    session: Session = Depends(get_session)
):
    """답변 수정"""
    statement = select(Answer).where(Answer.id == answer_id)
    answer = session.exec(statement).first()
    
    if not answer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Answer not found"
        )
    
    answer_data = answer_update.dict(exclude_unset=True)
    for field, value in answer_data.items():
        setattr(answer, field, value)
    
    answer.modified_at = datetime.now()
    
    session.add(answer)
    session.commit()
    session.refresh(answer)
    
    return answer

@router.delete("/{answer_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_answer(answer_id: int, session: Session = Depends(get_session)):
    """답변 삭제"""
    statement = select(Answer).where(Answer.id == answer_id)
    answer = session.exec(statement).first()
    
    if not answer:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Answer not found"
        )
    
    session.delete(answer)
    session.commit()
