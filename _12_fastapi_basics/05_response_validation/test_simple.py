"""
Simple User CRUD Response Model 검증 테스트

기본적인 CRUD 기능과 response model 검증을 테스트합니다.
"""

import requests
import json

BASE_URL = "http://localhost:8000"

def test_create_user():
    """1. 사용자 생성 - password 필드 제외 확인"""
    print("=== 1. 사용자 생성 (password 필드 제외) ===")
    
    user_data = {
        "username": "testuser",
        "email": "test@example.com",
        "password": "secret123"
    }
    
    response = requests.post(f"{BASE_URL}/users/", json=user_data)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print("👉 password 필드가 응답에서 제외되었는지 확인!")
    print()
    
    return response.json() if response.status_code == 201 else None

def test_get_users_list():
    """2. 사용자 목록 조회 - 공개 정보만"""
    print("=== 2. 사용자 목록 조회 (공개 정보만) ===")
    
    response = requests.get(f"{BASE_URL}/users/")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print("👉 id, username만 포함되었는지 확인!")
    print()

def test_get_single_user():
    """3. 단일 사용자 조회 - 상세 정보 (비밀번호 제외)"""
    print("=== 3. 단일 사용자 조회 (비밀번호 제외) ===")
    
    response = requests.get(f"{BASE_URL}/users/1")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
        print("👉 email은 포함, password는 제외되었는지 확인!")
    else:
        print(f"Error: {response.json()}")
    print()

def test_exclude_password():
    """4. response_model_exclude 사용"""
    print("=== 4. response_model_exclude 사용 ===")
    
    response = requests.get(f"{BASE_URL}/users/1/exclude-password")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
        print("👉 password만 제외되고 나머지 모든 필드 포함!")
    else:
        print(f"Error: {response.json()}")
    print()

def test_include_minimal():
    """5. response_model_include 사용"""
    print("=== 5. response_model_include 사용 ===")
    
    response = requests.get(f"{BASE_URL}/users/1/minimal")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
        print("👉 id, username만 포함되었는지 확인!")
    else:
        print(f"Error: {response.json()}")
    print()

def test_update_user():
    """6. 사용자 수정 - response_model_exclude_unset 사용"""
    print("=== 6. 사용자 수정 (exclude_unset) ===")
    
    update_data = {
        "username": "updated_user"
        # email은 의도적으로 제외
    }
    
    response = requests.patch(f"{BASE_URL}/users/1", json=update_data)
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
        print("👉 수정된 필드만 응답에 포함되었는지 확인!")
    else:
        print(f"Error: {response.json()}")
    print()

def test_get_active_users():
    """7. 활성 사용자 목록 조회"""
    print("=== 7. 활성 사용자 목록 조회 ===")
    
    response = requests.get(f"{BASE_URL}/users/active")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print("👉 활성 사용자만 공개 정보로 반환!")
    print()

def test_delete_user():
    """8. 사용자 삭제"""
    print("=== 8. 사용자 삭제 ===")
    
    response = requests.delete(f"{BASE_URL}/users/1")
    print(f"Status: {response.status_code}")
    if response.status_code == 204:
        print("✅ 사용자가 성공적으로 삭제되었습니다!")
    else:
        print(f"Error: {response.json()}")
    print()

def test_error_handling():
    """9. 에러 처리 테스트"""
    print("=== 9. 에러 처리 테스트 ===")
    
    # 존재하지 않는 사용자 조회
    response = requests.get(f"{BASE_URL}/users/999")
    print(f"Not found - Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
    print("👉 적절한 404 에러 메시지!")
    print()

def run_all_tests():
    """모든 테스트 실행"""
    print("🚀 Simple User CRUD Response Validation 테스트 시작")
    print("=" * 50)
    
    try:
        # 서버 연결 확인
        response = requests.get(f"{BASE_URL}/")
        if response.status_code != 200:
            print("❌ 서버가 실행되지 않았습니다. 먼저 'python main.py'를 실행하세요.")
            return
        
        print("✅ 서버 연결 성공!")
        print()
        
        # 테스트 실행
        test_create_user()
        test_get_users_list()
        test_get_single_user()
        test_exclude_password()
        test_include_minimal()
        test_update_user()
        test_get_active_users()
        test_delete_user()
        test_error_handling()
        
        print("🎉 모든 테스트 완료!")
        print("📖 API 문서: http://localhost:8000/docs")
        
    except requests.exceptions.ConnectionError:
        print("❌ 서버에 연결할 수 없습니다.")
        print("💡 먼저 'python main.py'를 실행하세요.")

if __name__ == "__main__":
    run_all_tests() 