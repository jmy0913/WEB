# FastAPI + SQLModel 간단한 CRUD API 예제

이 프로젝트는 FastAPI와 SQLModel을 사용하여 간단한 Hero 관리 REST API를 구현한 예제입니다.

## 📁 프로젝트 구조

```
06_fastapi_orm/
├── main.py             # 모듈화된 메인 FastAPI 애플리케이션
├── models.py           # SQLModel 데이터 모델 (Hero, Gender enum)
├── database.py         # 데이터베이스 설정 및 세션 관리
├── routes.py           # API 엔드포인트 라우터
├── database.db         # SQLite 데이터베이스 파일
├── requirements.txt    # 의존성 패키지
├── test_orm.py         # ORM 테스트 스크립트
└── README.md           # 프로젝트 문서
```

## 🚀 설치 및 실행

### 1. 의존성 설치
```bash
pip install -r requirements.txt
```

### 2. 애플리케이션 실행
```bash
uvicorn main:app --reload
```

### 3. API 문서 확인
브라우저에서 `http://127.0.0.1:8000/docs` 접속

## 📊 데이터 모델 (Hero)

```python
class Gender(str, Enum):
    MALE = "male"
    FEMALE = "female"

class Hero(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    age: int | None = Field(default=None, index=True)
    secret_name: str
    gender: Gender | None = Field(default=None, index=True)
```

### 필드 설명
- `id`: 기본키, 자동 증가
- `name`: 히어로 이름 (인덱스)
- `age`: 나이 (선택적, 인덱스)
- `secret_name`: 비밀 이름
- `gender`: 성별 (male/female만 허용, 선택적, 인덱스)

### Gender Enum
- **타입 안전성**: `male`, `female` 두 값만 허용
- **자동 검증**: FastAPI가 자동으로 유효성 검사 수행
- **API 문서화**: Swagger UI에서 드롭다운으로 선택 가능

## 🛠 API 엔드포인트

### 1. 히어로 생성 (POST)
```http
POST /heroes/
Content-Type: application/json

{
    "name": "Spider-Man",
    "age": 25,
    "secret_name": "Peter Parker",
    "gender": "male"
}
```

**응답:**
```json
{
    "id": 1,
    "name": "Spider-Man",
    "age": 25,
    "secret_name": "Peter Parker",
    "gender": "male"
}
```

### 2. 히어로 목록 조회 (GET)
```http
GET /heroes/?offset=0&limit=10
```

**응답:**
```json
[
    {
        "id": 1,
        "name": "Spider-Man",
        "age": 25,
        "secret_name": "Peter Parker",
        "gender": "male"
    }
]
```

**쿼리 파라미터:**
- `offset`: 시작 위치 (기본값: 0)
- `limit`: 최대 개수 (기본값: 100, 최대: 100)

### 3. 특정 히어로 조회 (GET)
```http
GET /heroes/{hero_id}
```

**응답:**
```json
{
    "id": 1,
    "name": "Spider-Man",
    "age": 25,
    "secret_name": "Peter Parker",
    "gender": "male"
}
```

### 4. 히어로 전체 업데이트 (PUT)
```http
PUT /heroes/{hero_id}
Content-Type: application/json

{
    "name": "Spider-Man Updated",
    "age": 26,
    "secret_name": "Peter Parker Updated",
    "gender": "male"
}
```

**특징:**
- 모든 필드를 업데이트 (완전 교체)
- 모든 필드가 필수

### 5. 히어로 부분 업데이트 (PATCH)
```http
PATCH /heroes/{hero_id}
Content-Type: application/json

{
    "age": 27
}
```

**특징:**
- 제공된 필드만 업데이트
- 다른 필드는 기존 값 유지

### 6. 성별로 히어로 조회 (GET)
```http
GET /heroes/gender/{gender}
```

**예시:**
```http
GET /heroes/gender/male?offset=0&limit=10
GET /heroes/gender/female?offset=0&limit=10
```

**응답:**
```json
[
    {
        "id": 1,
        "name": "Spider-Man",
        "age": 25,
        "secret_name": "Peter Parker",
        "gender": "male"
    }
]
```

**경로 파라미터:**
- `gender`: 성별 (`male` 또는 `female`만 허용)

**쿼리 파라미터:**
- `offset`: 시작 위치 (기본값: 0)
- `limit`: 최대 개수 (기본값: 100, 최대: 100)

### 7. 히어로 삭제 (DELETE)
```http
DELETE /heroes/{hero_id}
```

**응답:**
```json
{
    "ok": true
}
```

## 🔧 핵심 기술 스택

### FastAPI
- **비동기 웹 프레임워크**: 고성능 API 개발
- **자동 API 문서 생성**: Swagger UI 및 ReDoc 지원
- **타입 힌트 기반**: Pydantic을 통한 자동 검증

### SQLModel
- **FastAPI + SQLAlchemy 통합**: Pydantic과 SQLAlchemy의 장점 결합
- **타입 안전성**: Python 타입 힌트 완벽 지원
- **자동 스키마 생성**: API 스키마와 DB 모델 통합

### SQLite
- **경량 데이터베이스**: 파일 기반 데이터베이스
- **개발 환경에 최적**: 별도 서버 설치 불필요

## 💡 주요 구현 특징

### 1. 의존성 주입 (Dependency Injection)
```python
SessionDep = Annotated[Session, Depends(get_session)]

def create_hero(hero: Hero, session: SessionDep) -> Hero:
    # session은 자동으로 주입됨
```

### 2. 자동 데이터베이스 세션 관리
```python
def get_session():
    with Session(engine) as session:
        yield session
```
- 컨텍스트 매니저를 통한 자동 세션 관리
- 요청 완료 후 자동으로 세션 종료

### 3. 시작 이벤트 처리
```python
@app.on_event("startup")
def on_startup():
    create_db_and_tables()
```
- 애플리케이션 시작 시 테이블 자동 생성

### 4. 에러 처리
```python
if not hero:
    raise HTTPException(status_code=404, detail="Hero not found")
```
- 표준 HTTP 상태 코드 사용
- 명확한 에러 메시지 제공

## 🔍 PUT vs PATCH 차이점

### PUT (전체 업데이트)
- **용도**: 리소스 전체를 교체
- **특징**: 모든 필드가 필수
- **예시**: 히어로의 모든 정보를 새로운 데이터로 교체

### PATCH (부분 업데이트)
- **용도**: 리소스의 일부만 수정
- **특징**: 제공된 필드만 업데이트, 나머지는 유지
- **예시**: 히어로의 나이만 변경

## 🧪 테스트 방법

### 1. cURL 사용
```bash
# 히어로 생성
curl -X POST "http://127.0.0.1:8000/heroes/" \
     -H "Content-Type: application/json" \
     -d '{"name":"Iron Man","age":45,"secret_name":"Tony Stark","gender":"male"}'

# 히어로 조회
curl "http://127.0.0.1:8000/heroes/1"

# 성별로 히어로 조회
curl "http://127.0.0.1:8000/heroes/gender/male"

# 히어로 부분 업데이트
curl -X PATCH "http://127.0.0.1:8000/heroes/1" \
     -H "Content-Type: application/json" \
     -d '{"age":46}'
```

### 2. VS Code REST Client
`test_main.http` 파일을 사용하여 테스트 가능

### 3. Swagger UI
`http://127.0.0.1:8000/docs`에서 인터랙티브 테스트

## 📝 추가 학습 포인트

1. **SQLModel의 장점**: Pydantic과 SQLAlchemy의 통합
2. **FastAPI의 자동 검증**: 타입 힌트 기반 요청/응답 검증
3. **의존성 주입 패턴**: 코드 재사용성과 테스트 용이성
4. **RESTful API 설계**: HTTP 메서드별 적절한 용도
5. **데이터베이스 세션 관리**: 컨텍스트 매니저 활용

## 📚 참고 자료

**FastAPI ORM**

https://fastapi.tiangolo.com/ko/tutorial/sql-databases/

**SQLModel**: SQLAlchemy, pydantic 기반의 ORM 라이브러리

https://sqlmodel.tiangolo.com/


**Full Stack FastAPI Template**

https://github.com/fastapi/full-stack-fastapi-template

## 🚨 주의사항

1. **운영 환경**: SQLite 대신 PostgreSQL, MySQL 등 사용 권장
2. **보안**: 실제 운영 시 인증/인가 구현 필요
3. **에러 처리**: 더 세밀한 예외 처리 구현 권장
4. **로깅**: 운영 환경에서는 적절한 로깅 시스템 구축
5. **데이터 검증**: Gender enum 외에도 필요한 필드에 적절한 검증 규칙 추가
