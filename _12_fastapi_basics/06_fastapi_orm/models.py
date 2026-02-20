from enum import Enum

from sqlmodel import Field, SQLModel


class Gender(str, Enum):
    """
    성별 열거형
    - enum name: MALE, FEMALE (DB에 저장)
    - enum value: "male", "female" (endpoint 호출시 사용)
    """
    MALE = "male"
    FEMALE = "female"


class Hero(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    age: int | None = Field(default=None, index=True)
    secret_name: str
    gender: Gender | None = Field(default=None, index=True)
