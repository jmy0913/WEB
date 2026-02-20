# User CRUD with Response Validation


## 🎯 핵심 학습 내용

### 1. 기본 Response Model
- `response_model=UserResponse` - 비밀번호 자동 제외
- `response_model=List[UserPublic]` - 공개 정보만 목록 반환

### 2. 고급 Response Model 옵션
- `response_model_exclude={"password"}` - 특정 필드 제외
- `response_model_include={"id", "username"}` - 특정 필드만 포함
- `response_model_exclude_unset=True` - 설정되지 않은 필드 제외

### 3. CRUD 기능
- **Create**: 사용자 생성 (비밀번호 제외 응답)
- **Read**: 사용자 조회 (다양한 응답 형태)
- **Update**: 사용자 수정 (부분 업데이트)
- **Delete**: 사용자 삭제

## 📁 파일 구조

```
05_response_validation/
├── main.py           # 메인 FastAPI 애플리케이션 (8개 엔드포인트)
├── models.py         # SQLModel DB 모델 (향후 실제 DB 연동용)
├── schemas.py        # Pydantic 입출력 스키마 모델들
├── test_simple.py    # 테스트 스크립트
├── requirements.txt  # 의존성 패키지
└── README.md        # 이 파일
```

### 🏗️ 아키텍처 분리

- **models.py**: SQLModel을 사용한 데이터베이스 모델 (실제 DB 테이블과 매핑)
  - SQLModel은 Pydantic과 SQLAlchemy를 통합한 현대적인 ORM
  - 타입 안전성과 자동 검증 기능 제공
- **schemas.py**: Pydantic을 사용한 API 입출력 검증 스키마
  - `UserCreate`: 사용자 생성 요청
  - `UserUpdate`: 사용자 수정 요청  
  - `UserResponse`: 사용자 응답 (비밀번호 제외)
  - `UserPublic`: 공개용 사용자 정보 (최소 정보)
  - `UserInternal`: 내부 사용용 전체 정보

### 🔧 Pydantic Config 설정

각 스키마 클래스의 `Config` 내부 클래스는 다양한 검증과 변환 옵션을 제공합니다:

#### ORM 객체 변환 설정
```python
class Config:
    from_attributes = True  # SQLAlchemy 모델 → Pydantic 모델 변환 허용
```

#### 요청 JSON 검증 설정
```python
class Config:
    extra = "forbid"              # 정의되지 않은 추가 필드 금지
    case_sensitive = False        # 필드명 대소문자 구분 안함
    str_strip_whitespace = True   # 문자열 앞뒤 공백 자동 제거
    validate_assignment = True    # 할당 시에도 검증 수행
```

#### API 문서화 설정
```python
class Config:
    json_schema_extra = {         # Swagger UI 예시 데이터
        "example": {
            "username": "testuser",
            "email": "test@example.com"
        }
    }
```

## 🚀 실행 방법

### 1. 의존성 설치
```bash
pip install -r requirements.txt
```

### 2. 서버 실행
```bash
python main.py
```

### 3. 테스트 실행
```bash
python test_simple.py
```

### 4. API 문서 확인
- **Swagger UI**: http://localhost:8000/docs

## 📋 API 엔드포인트

| 메소드 | 엔드포인트               | Response Model                 | 설명                        |
| ------ | ------------------------ | ------------------------------ | --------------------------- |
| POST   | `/users/`                | `UserResponse`                 | 사용자 생성 (비밀번호 제외) |
| GET    | `/users/`                | `List[UserPublic]`             | 사용자 목록 (공개 정보만)   |
| GET    | `/users/{id}`            | `UserResponse`                 | 사용자 상세 (비밀번호 제외) |
| GET    | `/users/{id}/with-email` | `User` (exclude password)      | 특정 필드 제외              |
| GET    | `/users/{id}/minimal`    | `User` (include id,username)   | 특정 필드만 포함            |
| PATCH  | `/users/{id}`            | `UserResponse` (exclude_unset) | 사용자 수정                 |
| DELETE | `/users/{id}`            | -                              | 사용자 삭제                 |
| GET    | `/users/active`          | `List[UserPublic]`             | 활성 사용자 목록            |

## 🔍 Response Model 비교

### UserCreate (입력)
```json
{
  "username": "testuser",
  "email": "test@example.com",
  "password": "secret123"
}
```

### UserResponse (출력 - 비밀번호 제외)
```json
{
  "id": 1,
  "username": "testuser",
  "email": "test@example.com",
  "is_active": true
}
```

### UserPublic (출력 - 최소 정보)
```json
{
  "id": 1,
  "username": "testuser"
}
```

## 🧪 테스트 시나리오

`test_simple.py` 실행 시 확인할 수 있는 내용:

1. ✅ **사용자 생성**: password 필드 자동 제외
2. ✅ **목록 조회**: 공개 정보만 반환
3. ✅ **상세 조회**: 비밀번호 제외, 이메일 포함
4. ✅ **필드 제외**: `response_model_exclude` 동작
5. ✅ **필드 포함**: `response_model_include` 동작
6. ✅ **부분 수정**: `response_model_exclude_unset` 동작
7. ✅ **필터링**: 활성 사용자만 조회
8. ✅ **삭제**: HTTP 204 응답
9. ✅ **에러 처리**: 404 Not Found

## 💡 핵심 포인트

### 보안성 확보
```python
@app.post("/users/", response_model=UserResponse)
def create_user(user: UserCreate):
    # UserResponse에는 password 필드가 없어서 자동으로 제외됨
    return new_user  # password 포함된 dict이지만 응답에서는 제외
```

### 유연한 응답 제어
```python
# 특정 필드만 제외
@app.get("/users/{id}/with-email", 
         response_model=User, 
         response_model_exclude={"password"})

# 특정 필드만 포함  
@app.get("/users/{id}/minimal", 
         response_model=User, 
         response_model_include={"id", "username"})
```

### 부분 업데이트 처리
```python
@app.patch("/users/{id}", 
           response_model=UserResponse, 
           response_model_exclude_unset=True)
def update_user(user_id: int, user_update: UserUpdate):
    # 설정된 필드만 응답에 포함됨
    return user
```

### Config 설정 활용
```python
class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    password: str = Field(..., min_length=4)
    
    class Config:
        # 요청 검증을 위한 설정
        extra = "forbid"                # 추가 필드 금지
        str_strip_whitespace = True     # 공백 자동 제거
        
        # API 문서를 위한 예시
        json_schema_extra = {
            "example": {
                "username": "newuser",
                "password": "mypassword123"
            }
        }

class UserResponse(BaseModel):
    id: int
    username: str
    email: Optional[str]
    
    class Config:
        # ORM 객체 변환을 위한 설정
        from_attributes = True          # SQLAlchemy 모델 변환 허용
        
        # API 문서를 위한 예시
        json_schema_extra = {
            "example": {
                "id": 1,
                "username": "testuser",
                "email": "test@example.com"
            }
        }
```

## 🚀 실무 활용

이 패턴들은 다음과 같은 실무 시나리오에서 활용됩니다:

- **사용자 인증**: 로그인 시 토큰은 반환하되 비밀번호는 제외
- **프로필 API**: 본인/타인에 따라 다른 정보 노출
- **관리자 페이지**: 권한에 따른 차등 정보 제공
- **모바일 최적화**: 필수 필드만 전송하여 데이터 절약
- **데이터 검증**: Config 설정을 통한 자동 입력 검증 및 정제

---

**최소한의 코드로 FastAPI Response Model의 핵심 기능을 완전히 이해할 수 있습니다!** ✨ 