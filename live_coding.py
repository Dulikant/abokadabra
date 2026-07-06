import httpx 
import asyncio
import time

async def fetch_all_gather(urls):
    start_time = time.perf_counter()
    async with httpx.AsyncClient() as client:
        tasks = [client.get(url) for url in urls]
        responses = await asyncio.gather(*tasks)
    
    for response in responses:
        print(response.json())
    
    end_time = time.perf_counter()
    print(f"Total time taken: {end_time - start_time:.2f} seconds")


async def fetch_all(urls: list[str]):
    start_time = time.perf_counter()
    async with httpx.AsyncClient() as client:
        async with asyncio.TaskGroup() as task_group:
            tasks = [task_group.create_task(client.get(url)) for url in urls]
    for task in tasks:
        print(task.result().json())
    end_time = time.perf_counter()
    print(f"Total time taken: {end_time - start_time:.2f} seconds")

urls = [
    'https://jsonplaceholder.typicode.com/todos/1',
    'https://jsonplaceholder.typicode.com/todos/2',
    'https://jsonplaceholder.typicode.com/todos/3',
]

asyncio.run(fetch_all(urls))
print('-------------------------')
asyncio.run(fetch_all_gather(urls))


