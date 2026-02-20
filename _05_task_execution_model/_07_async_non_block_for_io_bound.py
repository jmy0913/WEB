import time
import asyncio
import aiohttp

async def io_task(n):
  print(f'io-bound 작업 {n} 시작')
  async with aiohttp.ClientSession() as session:
    async with session.get('https://httpbin.org/delay/2') as response:
      print(f'io-bound 작업 {n} 완료')
      return await response.json()

async def best_practice():
  tasks = [
    io_task(1), 
    io_task(2)
  ]
  results = await asyncio.gather(*tasks)
  print(results)

  
async def main():
  start = time.time()
  
  await best_practice()
  
  end = time.time()
  print(f'작업 완료: 총 소요시간 {end - start:.2f}초')

if __name__ == '__main__':
  asyncio.run(main())