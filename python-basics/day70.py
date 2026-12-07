import asyncio
import time

import httpx


async def worker(name, sec):
    print(f"{name} 开始")
    await asyncio.sleep(sec)
    print(f"{name} 结束")


async def demo_await_vs_task():
    t = time.time()
    await worker("A", 1)
    await worker("B", 1)
    print(time.time() - t)

    t = time.time()
    task1 = asyncio.create_task(worker("A", 1))
    task2 = asyncio.create_task(worker("B", 1))
    print("主协程：我已经在干别的了")
    await task1
    await task2
    print(time.time() - t)


async def demo_timeout():
    t = time.time()
    try:
        await asyncio.wait_for(worker("慢", 3), timeout=1)
    except asyncio.TimeoutError:
        print("超时了，不等人了")
    print(time.time() - t)


async def risky(name, sec, fail):
    await asyncio.sleep(sec)
    if fail:
        raise ValueError(f"{name} 炸了")
    return f"{name} 正常"


async def demo_gather_error():
    try:
        await asyncio.gather(
            risky("A", 0.2, False), risky("B", 0.5, True), risky("C", 1, False)
        )
    except ValueError as e:
        print(e)

    results = await asyncio.gather(
        risky("A", 0.2, False),
        risky("B", 0.5, True),
        risky("C", 1, False),
        return_exceptions=True,
    )
    for x in results:
        print(type(x), x)


URLS = [
    "https://www.baidu.com",
    "https://www.qq.com",
    "https://cn.bing.com",
]


async def fetch_url(client, url):
    r = await client.get(url)
    return (url, r.status_code, len(r.text))


async def serial_urls():
    t = time.time()
    async with httpx.AsyncClient(timeout=10) as client:
        for u in URLS:
            result = await fetch_url(client, u)
            print(result)
    return time.time() - t


async def concurrent_urls():
    t = time.time()
    async with httpx.AsyncClient(timeout=10) as client:
        result = await asyncio.gather(
            fetch_url(client, URLS[0]),
            fetch_url(client, URLS[1]),
            fetch_url(client, URLS[2]),
        )
        for i in result:
            print(i)
    return time.time() - t


def main():
    print("=== 任务1 await vs create_task ===")
    asyncio.run(demo_await_vs_task())

    print("=== 任务2 wait_for 超时 ===")
    asyncio.run(demo_timeout())

    print("=== 任务3 gather 异常 ===")
    asyncio.run(demo_gather_error())

    print("=== 任务5A 串行请求 ===")
    print("耗时:", asyncio.run(serial_urls()))

    print("=== 任务5B 并发请求 ===")
    print("耗时:", asyncio.run(concurrent_urls()))


if __name__ == "__main__":
    main()
