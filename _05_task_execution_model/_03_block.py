import time
import requests 

def main():
  """
  requests 모듈은 서버응답이 올때까지 함수내부에 블럭처리
  """
  start = time.time()
  print('작업 시작')
  for i in range(3):
    response = requests.get('https://httpbin.org/delay/2')
    print(f'작업{i} 완료: {response.status_code}') # 100/200/300/400/500
  end = time.time()
  print(f'작업 완료: 총 소요시간 {end - start:.2f}초')

if __name__ == '__main__':
  main()