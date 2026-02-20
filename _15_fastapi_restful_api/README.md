# QnA FastAPI Restful API


## 주요 기능

- **질문(Question) CRUD API**
  - 질문 목록 조회
  - 특정 질문 조회
  - 질문 생성
  - 질문 수정
  - 질문 삭제

- **답변(Answer) CRUD API**
  - 답변 목록 조회
  - 특정 답변 조회
  - 특정 질문의 답변 목록 조회
  - 답변 생성
  - 답변 수정
  - 답변 삭제

- **자동 API 문서화**
  - Swagger UI: `/docs/`
  - ReDoc: `/redoc/`

## 기술 스택

- **FastAPI**: 고성능 웹 프레임워크
- **SQLModel**: Pydantic 기반 ORM
- **PyMySQL**: MySQL 데이터베이스 연결
- **Uvicorn**: ASGI 서버

## 설치 및 실행

### 1. 의존성 설치
```bash
pip install -r requirements.txt
```

### 2. 데이터베이스 설정
MySQL에서 `qnadb` 데이터베이스와 `django` 사용자가 생성되어 있어야 합니다.

```sql
CREATE DATABASE qnadb CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'django'@'localhost' IDENTIFIED BY 'django';
GRANT ALL PRIVILEGES ON qnadb.* TO 'django'@'localhost';
FLUSH PRIVILEGES;
```

### 3. 애플리케이션 실행

#### 방법 1: uvicorn 직접 실행
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

#### 방법 2: Python 스크립트 실행
```bash
python run.py
```

#### 방법 3: main.py 직접 실행
```bash
python main.py
```

### 4. API 문서 접속
- Swagger UI: http://localhost:8000/docs/
- ReDoc: http://localhost:8000/redoc/
- API 루트: http://localhost:8000/

## API 엔드포인트

### 질문 API
- `GET /api/questions/` - 질문 목록 조회
- `GET /api/questions/{question_id}` - 특정 질문 조회
- `POST /api/questions/` - 질문 생성
- `PUT /api/questions/{question_id}` - 질문 수정
- `DELETE /api/questions/{question_id}` - 질문 삭제

### 답변 API
- `GET /api/answers/` - 답변 목록 조회
- `GET /api/answers/{answer_id}` - 특정 답변 조회
- `GET /api/answers/question/{question_id}` - 특정 질문의 답변 목록
- `POST /api/answers/` - 답변 생성
- `PUT /api/answers/{answer_id}` - 답변 수정
- `DELETE /api/answers/{answer_id}` - 답변 삭제

### 기타 API
- `GET /health/` - 헬스 체크

## 데이터베이스 구조

### 테이블
- `auth_user`: 사용자 정보 (Django 호환)
- `qna_question`: 질문 데이터
- `qna_answer`: 답변 데이터
- `qna_question_voter`: 질문 투표 관계
- `qna_answer_voter`: 답변 투표 관계

## Django와의 차이점

1. **ORM**: Django ORM → SQLModel
2. **웹 프레임워크**: Django REST Framework → FastAPI
3. **자동 문서화**: drf-yasg → FastAPI 내장 Swagger/ReDoc
4. **데이터 검증**: Django Serializers → Pydantic Models
5. **성능**: Django는 동기 처리, FastAPI는 비동기 처리 지원

## 프로젝트 구조

```
fastapi_qna/
├── main.py              # FastAPI 애플리케이션 메인 파일
├── models.py            # 데이터베이스 모델 정의 (SQLModel)
├── schemas.py           # API 요청/응답 스키마 정의 (Pydantic)
├── database.py          # 데이터베이스 연결 설정
├── run.py              # 애플리케이션 실행 스크립트
├── requirements.txt     # Python 의존성 목록
└── routers/            # API 라우터 모듈
    ├── __init__.py
    ├── questions.py     # 질문 관련 API 엔드포인트
    └── answers.py       # 답변 관련 API 엔드포인트
```

### 모듈 분리 구조

- **models.py**: 데이터베이스 테이블과 관계를 정의하는 SQLModel 클래스들
  - `User`, `Question`, `Answer`, `QuestionVote`, `AnswerVote`
- **schemas.py**: API 요청/응답을 위한 Pydantic 스키마들
  - `QuestionCreate`, `QuestionRead`, `QuestionUpdate`, `QuestionReadWithAuthor`
  - `AnswerCreate`, `AnswerRead`, `AnswerUpdate`, `AnswerReadWithAuthor`
  - `UserCreate`, `UserRead`, `UserBase`

## 개발 참고사항

- 현재 인증 시스템은 구현되지 않았습니다 (author_id=1로 고정)
- 투표 기능은 모델만 정의되어 있고 API는 미구현 상태입니다
- 프로덕션 환경에서는 환경변수를 통한 설정 관리가 필요합니다
- 모델과 스키마가 분리되어 있어 유지보수가 용이합니다
