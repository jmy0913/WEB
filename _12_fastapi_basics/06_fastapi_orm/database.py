from typing import Annotated

from fastapi import Depends
from sqlmodel import Session, SQLModel, create_engine

from models import Hero, Gender


sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

connect_args = {"check_same_thread": False}
engine = create_engine(sqlite_url, connect_args=connect_args)


def create_db_and_tables():
    # 데이터베이스에 테이블이 존재하지 않는 경우에만 생성
    # SQLModel.metadata.create_all()은 이미 존재하는 테이블은 건드리지 않음
    SQLModel.metadata.create_all(engine)
    
    # 샘플 데이터는 Hero 테이블이 비어있을 때만 추가
    with Session(engine) as session:
        # Hero 테이블에 데이터가 있는지 확인
        existing_hero = session.query(Hero).first()
        if not existing_hero:
            session.add(Hero(name="Spider-Man", secret_name="Peter Parker", age=25, gender=Gender.MALE))
            session.add(Hero(name="Iron Man", secret_name="Tony Stark", age=45, gender=Gender.MALE))
            session.add(Hero(name="Wonder Woman", secret_name="Diana Prince", age=30, gender=Gender.FEMALE))
            session.commit()


def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]
