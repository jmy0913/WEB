import time 
import asyncio
import aiohttp

async def fetch_url(session, url, n):
  print(f'[논블러킹] {n}번째 요청 시작')
  async with session.get(url) as response:
      data = await response.json()
      print(f'[논블러킹] {n}번째 요청 응답: {response.status}')
      return data

async def main():
  """
  논블럭(비동기) 처리 방식
  - asyncio + aiohttp 모듈 
  - aiohttp의 비동기세션객체를 사용해서 http요청 비동기방식으로 요청(논블럭)
  """
  start = time.time()
  print('작업 시작')

  async with aiohttp.ClientSession() as session:
    tasks = [
      fetch_url(session, 'https://httpbin.org/delay/2', i)
        for i in range(3)
    ]
    results = await asyncio.gather(*tasks)
    
  end = time.time()
  print(f'작업 완료: 총 소요시간 {end - start:.2f}초')
  print(results)


if __name__ == '__main__':
  asyncio.run(main())