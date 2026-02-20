from fastapi import APIRouter, Form
from typing import Annotated

from pydantic import BaseModel

router = APIRouter(prefix="/form_urlencoded", tags=["form_urlencoded"])

"""
Form()은 요청의 콘텐츠 타입이 application/x-www-form-urlencoded 또는 multipart/form-data일 때 
바디를 폼 필드로 바인딩하기 위한 의존성 선언 도우미이다.

Form()을 사용하는 경우
- HTML 웹페이지에서 form[method=POST]요청 
- REST요청에서 form-data 또는 x-www-form-urlencoded 요청하는 경우
"""

@router.post("/login/")
async def login(
    username: str = Form(...),   # ... : 필수 필드임을 의미
    password: str = Form(...),   # 인라인 주석: 폼 데이터에서 주입
    remember: bool = Form(False) # 기본값 False, 체크박스 같은 필드에 유용
):
    return {"username": username, "password": "*" * len(password), "remember": remember}


# 폼모델을 작성해서 처리하는 것 또한 가능하다.
class FormData(BaseModel):
    username: str
    password: str
    remember: bool


@router.post("/login2/")
async def login(data: Annotated[FormData, Form()]):
    return data
