import time

def task_sync(n):
  """동기적 작업함수"""
  print(f'작업{n} 시작')
  time.sleep(1)
  print(f'작업{n} 종료')

def main():
  start = time.time()
  for i in range(3):
    task_sync(i)
  end = time.time()
  print(f'총 소요시간 {end - start:.2f}초')

if __name__ == '__main__':
  main()
