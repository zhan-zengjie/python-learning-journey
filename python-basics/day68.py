import os


def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n - 1)


def fib(n):
    if n == 1 or n == 2:
        return 1
    return fib(n - 1) + fib(n - 2)


def hanoi(n, start, mid, end):
    if n == 1:
        print(f"从{start}移到{end}")
    else:
        hanoi(n - 1, start, end, mid)
        print(f"从{start}移到{end}")
        hanoi(n - 1, mid, start, end)


def list_files(path):
    for name in os.listdir(path):
        full = os.path.join(path, name)
        if os.path.isdir(full):
            list_files(full)
        else:
            print(full)


cache = {}


def fib_memo(n):
    if n in cache:
        return cache[n]
    if n == 1 or n == 2:
        return 1
    result = fib_memo(n - 1) + fib_memo(n - 2)
    cache[n] = result
    return result


if __name__ == "__main__":
    print(factorial(5))
    print(fib(10))
    hanoi(3, "A", "B", "C")
    list_files(r"D:\code_work\python-basics")
    print(fib_memo(30))
