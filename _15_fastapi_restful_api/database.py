from sqlmodel import SQLModel, create_engine, Session
from typing import Generator
import pymysql

# MySQL 데이터베이스 연결 설정
DATABASE_URL = "mysql+pymysql://django:django@localhost:3306/qnadb"

# SQLModel 엔진 생성
engine = create_engine(
    DATABASE_URL,
    echo=True,  # SQL 쿼리 로깅 (개발 시에만 사용)
    pool_pre_ping=True,  # 연결 상태 확인
    pool_recycle=300,  # 연결 재사용 시간
)

def create_db_and_tables():
    """데이터베이스 테이블 생성"""
    SQLModel.metadata.create_all(engine)

def get_session() -> Generator[Session, None, None]:
    """데이터베이스 세션 의존성"""
    with Session(engine) as session:
        yield session
