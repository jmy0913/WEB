#!/usr/bin/env python3
"""
FastAPI QnA API 테스트 스크립트
"""
import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:8000"

def test_hello():
    """Hello World 테스트"""
    print("=== Hello World 테스트 ===")
    response = requests.get(f"{BASE_URL}/hello/")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print()

def test_health():
    """헬스 체크 테스트"""
    print("=== 헬스 체크 테스트 ===")
    response = requests.get(f"{BASE_URL}/health/")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    print()

def test_questions():
    """질문 API 테스트"""
    print("=== 질문 API 테스트 ===")
    
    # 1. 질문 생성
    print("1. 질문 생성")
    question_data = {
        "subject": "FastAPI 테스트 질문",
        "content": "FastAPI로 변환된 QnA API 테스트입니다."
    }
    response = requests.post(f"{BASE_URL}/api/questions/", json=question_data)
    print(f"Status: {response.status_code}")
    if response.status_code == 201:
        created_question = response.json()
        print(f"Created Question ID: {created_question['id']}")
        question_id = created_question['id']
    else:
        print(f"Error: {response.text}")
        return
    
    # 2. 질문 목록 조회
    print("\n2. 질문 목록 조회")
    response = requests.get(f"{BASE_URL}/api/questions/")
    print(f"Status: {response.status_code}")
    questions = response.json()
    print(f"Questions count: {len(questions)}")
    
    # 3. 특정 질문 조회
    print(f"\n3. 질문 ID {question_id} 조회")
    response = requests.get(f"{BASE_URL}/api/questions/{question_id}")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        question = response.json()
        print(f"Subject: {question['subject']}")
    
    print()

def test_answers():
    """답변 API 테스트"""
    print("=== 답변 API 테스트 ===")
    
    # 먼저 질문이 있는지 확인
    response = requests.get(f"{BASE_URL}/api/questions/")
    questions = response.json()
    
    if not questions:
        print("테스트를 위한 질문이 없습니다.")
        return
    
    question_id = questions[0]['id']
    
    # 1. 답변 생성
    print(f"1. 질문 ID {question_id}에 답변 생성")
    answer_data = {
        "content": "FastAPI로 변환된 답변입니다.",
        "question_id": question_id
    }
    response = requests.post(f"{BASE_URL}/api/answers/", json=answer_data)
    print(f"Status: {response.status_code}")
    if response.status_code == 201:
        created_answer = response.json()
        print(f"Created Answer ID: {created_answer['id']}")
        answer_id = created_answer['id']
    else:
        print(f"Error: {response.text}")
        return
    
    # 2. 특정 질문의 답변 목록 조회
    print(f"\n2. 질문 ID {question_id}의 답변 목록 조회")
    response = requests.get(f"{BASE_URL}/api/answers/question/{question_id}")
    print(f"Status: {response.status_code}")
    answers = response.json()
    print(f"Answers count: {len(answers)}")
    
    print()

def main():
    """메인 테스트 함수"""
    print("FastAPI QnA API 테스트 시작")
    print("=" * 50)
    
    try:
        test_hello()
        test_health()
        test_questions()
        test_answers()
        
        print("모든 테스트 완료!")
        print("\nSwagger UI: http://localhost:8000/docs/")
        print("ReDoc: http://localhost:8000/redoc/")
        
    except requests.exceptions.ConnectionError:
        print("ERROR: API 서버에 연결할 수 없습니다.")
        print("서버가 실행 중인지 확인하세요: python run.py")
    except Exception as e:
        print(f"ERROR: {e}")

if __name__ == "__main__":
    main()
