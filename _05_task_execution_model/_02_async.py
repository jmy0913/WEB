import asyncio

async def async_task(n):
  """ 비동기처리 함수"""
  print(f'작업{n} 시작')
  await asyncio.sleep(1)
  print(f'작업{n} 완료')


async def main():
  start = asyncio.get_event_loop().time()
  # 비동기작업 coroutine 생성
  tasks = [asyncio.create_task(async_task(i)) for i in range(3)]
  # 비동기작업 실행
  await asyncio.gather(*tasks)
  end = asyncio.get_event_loop().time()
  print(f'총 소요시간 {end - start:.2f}초')

if __name__ == '__main__':
  asyncio.run(main())