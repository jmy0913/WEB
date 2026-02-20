from fastapi import FastAPI, HTTPException, status
from typing import List
from schemas import UserCreate, UserUpdate, UserResponse, UserPublic, UserInternal

app = FastAPI(
    title="User CRUD with Response Validation",
    description="Response Model 검증 예제",
    version="1.0.0"
)

# 가짜 데이터베이스 (딕셔너리 형태로 저장)
fake_users_db = [
    {"id": 0, "username": "honggd", "email": None, "password": "1234", "is_active": True},
    {"id": 1, "username": "sinsa", "email": "sinsa@example.com", "password": "1234", "is_active": False},
]
user_id_counter = fake_users_db[-1]["id"]

@app.get("/")
def root():
    return {"message": "User CRUD with Response Validation"}

# 1. 기본 response_model - 비밀번호 제외
@app.post("/users/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate):
    """사용자 생성 - password 필드가 응답에서 자동 제외됨"""
    global user_id_counter
    user_id_counter += 1
    
    new_user = {
        "id": user_id_counter,
        "username": user.username,
        "email": user.email,
        "password": user.password,  # DB에는 저장되지만 응답에서는 제외
        "is_active": True
    }
    fake_users_db.append(new_user)
    return new_user

# 2. List 타입 response_model - 공개 정보만
@app.get("/users/", response_model=List[UserPublic])
def get_users():
    """사용자 목록 조회 - 공개 정보만 반환"""
    return fake_users_db

# 3. 단일 사용자 조회 - 상세 정보 (비밀번호 제외)
@app.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int):
    """사용자 상세 조회 - 비밀번호 제외하고 반환"""
    user = next((u for u in fake_users_db if u["id"] == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# 4. response_model_exclude 사용 - 특정 필드 제외
@app.get("/users/{user_id}/exclude-password", response_model=UserInternal, response_model_exclude={"password"})
def get_user_exclude_password(user_id: int):
    """특정 필드(password) 제외하고 반환"""
    user = next((u for u in fake_users_db if u["id"] == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# 5. response_model_include 사용 - 특정 필드만 포함
@app.get("/users/{user_id}/minimal", response_model=UserInternal, response_model_include={"id", "username"})
def get_user_minimal(user_id: int):
    """특정 필드(id, username)만 포함하여 반환"""
    user = next((u for u in fake_users_db if u["id"] == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# 6. - response_model_exclude_none - 설정되지 않은 필드는 응답에서 제외
@app.get("/users/{user_id}/exclude-none", response_model=UserInternal,  response_model_exclude_none=True)
def get_user_exclude_none(user_id: int):
    """설정되지 않은 필드는 응답에서 제외"""
    user = next((u for u in fake_users_db if u["id"] == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# 7. 사용자 수정 
@app.patch("/users/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user_update: UserUpdate):
    """사용자 정보 부분 수정"""
    user = next((u for u in fake_users_db if u["id"] == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # 제공된 필드만 업데이트
    if user_update.username is not None:
        user["username"] = user_update.username
    if user_update.email is not None:
        user["email"] = user_update.email
    
    return user

# 8. 사용자 삭제
@app.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int):
    """사용자 삭제"""
    global fake_users_db
    user = next((u for u in fake_users_db if u["id"] == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    fake_users_db = [u for u in fake_users_db if u["id"] != user_id]

# 8. 활성 사용자만 조회 - 필터링된 목록
@app.get("/users/active", response_model=List[UserPublic])
def get_active_users():
    """활성 사용자만 조회"""
    active_users = [u for u in fake_users_db if u["is_active"]]
    return active_users

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000) 