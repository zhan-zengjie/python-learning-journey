import time


def timer_decorator(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"耗时: {end - start:.2f} 秒")
        return result

    return wrapper


def log_decorator(func):
    def wrapper(*args, **kwargs):
        print("开始调用")
        result = func(*args, **kwargs)
        print("结束调用")
        return result

    return wrapper


def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result

        return wrapper

    return decorator


@log_decorator
def greet(name):
    return f"你好, {name}"


@log_decorator
def add(a, b):
    return a + b


@timer_decorator
def slow_task(n):
    time.sleep(n)
    return "完成"


@repeat(3)
def say():
    print("你好")


@repeat(3)
def double(x):
    return x * 2


if __name__ == "__main__":
    print(greet("张三"))
    print(add(2, 3))
    print(greet(name="李四"))
    print(slow_task(1))
    say()
    print(double(5))
