import asyncio

import httpx


async def one_hitokoto():
    async with httpx.AsyncClient(timeout=10) as client:
        r = await client.get("https://v1.hitokoto.cn/")
        data = r.json()
        print(data["hitokoto"], "——", data["from"])


async def one_user():
    async with httpx.AsyncClient(timeout=10) as client:
        r = await client.get("https://api.github.com/users/octocat")
        data = r.json()
        print(data["login"], data["public_repos"], data["followers"])


USERS = ["octocat", "torvalds", "python"]


async def fetch_user(client, name):
    r = await client.get(f"https://api.github.com/users/{name}")
    data = r.json()
    return (data["login"], data["public_repos"], data["followers"])


async def concurrent_users():
    async with httpx.AsyncClient(timeout=10) as client:
        results = await asyncio.gather(
            fetch_user(client, USERS[0]),
            fetch_user(client, USERS[1]),
            fetch_user(client, USERS[2]),
        )
        for i in results:
            print(i)


async def fetch_user_strict(client, name):
    r = await client.get(f"https://api.github.com/users/{name}")
    r.raise_for_status()
    data = r.json()
    return (data["login"], data["public_repos"], data["followers"])


async def tolerant_users():
    names = ["octocat", "this-user-does-not-exist-12345", "python"]
    async with httpx.AsyncClient(timeout=10) as client:
        results = await asyncio.gather(
            fetch_user_strict(client, names[0]),
            fetch_user_strict(client, names[1]),
            fetch_user_strict(client, names[2]),
            return_exceptions=True,
        )
        for x in results:
            if isinstance(x, Exception):
                print(type(x))
                print(x)
            else:
                print(x)


def main():
    print("=== 任务1 一言 ===")
    asyncio.run(one_hitokoto())

    print("=== 任务2 单个用户 ===")
    asyncio.run(one_user())

    print("=== 任务3 并发用户 ===")
    asyncio.run(concurrent_users())

    print("=== 任务4 容错 ===")
    asyncio.run(tolerant_users())


if __name__ == "__main__":
    main()
