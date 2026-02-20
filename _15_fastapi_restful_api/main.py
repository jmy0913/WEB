from fastapi import FastAPI, Depends
from fastapi.responses import JSONResponse
from sqlmodel import Session
from sqlalchemy import text

from database import create_db_and_tables, get_session
from routers import questions, answers

# FastAPI 앱 생성
app = FastAPI(
    title="QnA API",
    description="QnA API with FastAPI and SQLModel",
    version="1.0.0",
    docs_url="/docs/",  # Django의 /swagger/ 경로와 동일
    redoc_url="/redoc/",   # Django의 /redoc/ 경로와 동일
)

# 데이터베이스 초기설정이 필요한 경우
# @app.on_event("startup")
# def on_startup():
#     create_db_and_tables()

# 라우터 등록
app.include_router(questions.router)
app.include_router(answers.router)

# 루트 엔드포인트
@app.get("/", tags=["general"])
def root():
    """API 루트 엔드포인트"""
    return {
        "message": "QnA API with FastAPI and SQLModel",
        "openapi(swagger)": "/docs/",
        "redoc": "/redoc/"
    }

# 헬스 체크 엔드포인트
@app.get("/health/", tags=["general"])
def health_check(session: Session = Depends(get_session)):
    """데이터베이스 연결 상태 확인"""
    try:
        # 간단한 쿼리로 데이터베이스 연결 확인
        session.exec(text("SELECT 1")).first()
        return {"status": "healthy", "database": "connected"}
    except Exception as e:
        return JSONResponse(
            status_code=503, # 503 Service Unavailable
            content={"status": "unhealthy", "database": "disconnected", "error": str(e)}
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
