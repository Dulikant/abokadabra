import time
import asyncio


async def event_function(param: int) -> None:
    print(f"Event function started: {param}")
    await asyncio.sleep(param)
    print(f"Event function completed: {param}")


async def main() -> None:
    start = time.perf_counter()
    await asyncio.gather(*[event_function(i) for i in range(1, 26)])
    end = time.perf_counter()
    print(f"Total time taken: {end - start}")


if __name__ == "__main__":
    asyncio.run(main())
