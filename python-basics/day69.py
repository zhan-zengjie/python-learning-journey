import asyncio
import time


def serial_jobs():
    t = time.time()
    for name in ["A", "B", "C"]:
        print("start", name)
        time.sleep(1)
        print("end", name)
    return time.time() - t


async def job(name, sec):
    print("start", name)
    await asyncio.sleep(sec)
    print("end", name)


async def concurrent_jobs():
    t = time.time()
    await asyncio.gather(job("A", 1), job("B", 1), job("C", 1))
    return time.time() - t


async def fetch(name, sec):
    await asyncio.sleep(sec)
    return f"{name} 完成"


async def concurrent_fetch():
    t = time.time()
    results = await asyncio.gather(fetch("A", 0.5), fetch("B", 1), fetch("C", 1.5))
    print(type(results))
    for result in results:
        print(result)
        print(type(result))
    return time.time() - t


def main():
    print("=== 任务1 串行 ===")
    print("耗时:", serial_jobs())

    print("=== 任务2 asyncio ===")
    print("耗时:", asyncio.run(concurrent_jobs()))

    print("=== 任务4 带返回值 ===")
    print("耗时:", asyncio.run(concurrent_fetch()))


if __name__ == "__main__":
    main()
