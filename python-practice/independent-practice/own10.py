import asyncio

import httpx

BASE = "https://api.github.com/users"


async def one_repo_list():
    async with httpx.AsyncClient(timeout=10) as client:
        r = await client.get(f"{BASE}/octocat/repos", params={"per_page": 100})
        repos = r.json()
        print(len(repos))
        for repo in repos:
            print(repo["name"])
            print(repo["stargazers_count"])


def top_repos(repos, n):
    return sorted(repos, key=lambda r: r["stargazers_count"], reverse=True)[:n]


async def fetch_repos(client, name):
    r = await client.get(f"{BASE}/{name}/repos", params={"per_page": 100})
    return r.json()


async def concurrent_top3():
    async with httpx.AsyncClient(timeout=10) as client:
        persons = await asyncio.gather(
            fetch_repos(client, "torvalds"), fetch_repos(client, "python")
        )
        for repos in persons:
            for repo in top_repos(repos, 3):
                print(repo["name"], repo["stargazers_count"])
                print(repo["language"] or "未知")
                print(repo["owner"]["login"])


async def page_two():
    async with httpx.AsyncClient(timeout=10) as client:
        r = await client.get(f"{BASE}/octocat/repos", params={"per_page": 3, "page": 2})
        repos = r.json()
        print(len(repos))
        for repo in repos:
            print(repo["name"])
            print(repo["stargazers_count"])


def main():
    print("=== 任务1 仓库列表 ===")
    asyncio.run(one_repo_list())

    print("=== 任务3 并发取前3 ===")
    asyncio.run(concurrent_top3())

    print("=== 任务4 第二页 ===")
    asyncio.run(page_two())


if __name__ == "__main__":
    main()
