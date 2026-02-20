import time
from multiprocessing import Process
from threading import Thread

def calculate():
  print('cpu-bound 작업 시작')
  total = 0
  for i in range(10**8):
    total += i
  print('cpu-bound 작업 완료')

def best_practice():
  # 프로세스 실행
  process1 = Process(target=calculate)
  process2 = Process(target=calculate)
  process1.start()
  process2.start()

  # 프로세스 종료 대기
  process1.join()
  process2.join()

def anti_pattern():
  # 스레드 실행
  thread1 = Thread(target=calculate)
  thread2 = Thread(target=calculate)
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