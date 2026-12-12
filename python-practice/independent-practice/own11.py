def make_counter(start=0):
    count = start

    def add_1():
        nonlocal count
        count += 1
        return count

    return add_1


def make_multiplier(n):
    def f(x):
        return x * n

    return f


def repeat(times):
    def decorator(func):
        def wrapper():
            for _ in range(times):
                result = func()
            return result

        return wrapper

    return decorator


if __name__ == "__main__":
    counter = make_counter(10)
    print(counter())
    print(counter())

    double = make_multiplier(2)
    print(double(5))

    @repeat(3)
    def say_hi():
        print("hi")
        return "done"

    print(say_hi())
