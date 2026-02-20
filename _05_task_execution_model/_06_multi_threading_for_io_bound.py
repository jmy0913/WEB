import time
from multiprocessing import Process
from threading import Thread
import requests

def io_task():
  print('io-bound 작업 시작')
  requests.get('https://httpbin.org/delay/2')
  print('io-bound 작업 완료')

def anti_pattern():
  # 프로세스 실행
  process1 = Process(target=io_task)
  process2 = Process(target=io_task)
  process1.start()
  process2.start()

  # 프로세스 종료 대기
  process1.join()
  process2.join()

def best_practice():
  # 스레드 실행
  thread1 = Thread(target=io_task)
  thread2 = Thread(target=io_task)
  thread1.start()
  thread2.start()

  # 스레드 종료 대기
  thread1.join()
  thread2.join()
  
def main():
  start = time.time()
  
  # best_practice()
  anti_pattern()

  end = time.time()
  print(f'작업 완료: 총 소요시간 {end - start:.2f}초')

if __name__ == '__main__':
  main()