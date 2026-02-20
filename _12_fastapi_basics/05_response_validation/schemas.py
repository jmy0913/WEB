"""
Pydantic 스키마 정의

API 요청/응답 데이터 검증을 위한 스키마들을 정의합니다.
"""

from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class UserBase(BaseModel):
    """사용자 기본 스키마
    
    공통으로 사용되는 사용자 필드들을 정의합니다.
    """
    username: str = Field(..., min_length=3, max_length=50, description="사용자명 (3-50자)")
    email: Optional[EmailStr] = Field(None, description="이메일 주소 (선택사항)")

class UserCreate(UserBase):
    """사용자 생성 요청 스키마
    
    새로운 사용자를 생성할 때 클라이언트에서 전송하는 데이터 구조입니다.
    """
    password: str = Field(..., min_length=4, description="비밀번호 (최소 4자)")

class UserUpdate(BaseModel):
    """사용자 수정 요청 스키마
    
    사용자 정보를 부분적으로 수정할 때 사용하는 스키마입니다.
    모든 필드가 선택사항입니다.
    """
    username: Optional[str] = Field(None, min_length=3, max_length=50, description="수정할 사용자명")
    email: Optional[EmailStr] = Field(None, description="수정할 이메일 주소")

class UserResponse(UserBase):
    """사용자 응답 스키마 (비밀번호 제외)
    
    사용자 정보를 반환할 때 사용하는 스키마입니다.
    보안상 비밀번호는 제외됩니다.
    """
    id: int = Field(..., description="사용자 고유 ID")
    is_active: bool = Field(True, description="활성 상태")

    class Config:
        from_attributes = True  # SQLAlchemy 모델과 호환
        json_schema_extra = {
            "example": {
                "id": 1,
                "username": "testuser",
                "email": "test@example.com",
                "is_active": True
            }
        }

class UserPublic(BaseModel):
    """공개용 사용자 스키마 (최소 정보만)
    
    사용자 목록 조회시 사용하는 공개 정보만 포함한 스키마입니다.
    이메일과 같은 개인정보는 제외됩니다.
    """
    id: int = Field(..., description="사용자 고유 ID")
    username: str = Field(..., description="사용자명")

    class Config:
        from_attributes = True  # SQLAlchemy 모델과 호환. UserPublic.from_orm(모델)과 같이 변환가능
        json_schema_extra = { # Swagger UI에서 스키마 예시 노출
            "example": {
                "id": 1,
                "username": "testuser"
            }
        }

# 내부적으로만 사용하는 전체 사용자 정보 스키마
class UserInternal(UserBase):
    """내부 사용을 위한 전체 사용자 정보 스키마
    
    비밀번호를 포함한 전체 사용자 정보입니다.
    주로 인증/인가 과정에서 내부적으로만 사용됩니다.
    """
    id: int = Field(..., description="사용자 고유 ID")
    password: str = Field(..., description="해시된 비밀번호")
    is_active: bool = Field(True, description="활성 상태")

    class Config:
        from_attributes = True  # SQLAlchemy 모델과 호환. UserInternal.from_orm(모델)과 같이 변환가능
