def make_multiplier(n):
    def multiplier(x):
        return n * x

    return multiplier


def make_counter():
    count = 0

    def alter_count():
        nonlocal count
        count += 1
        return count

    return alter_count


def make_counter2(start=0, step=1):
    count = start

    def alter_count2():
        nonlocal count
        count += step
        return count

    return alter_count2


def make_recorder():
    my_list = []

    def record(x):
        my_list.append(x)
        return my_list

    return record


if __name__ == "__main__":
    times3 = make_multiplier(3)
    double = make_multiplier(2)
    print(times3(10))
    print(double(10))

    c1 = make_counter()
    print(c1())
    print(c1())
    c2 = make_counter()
    print(c2())

    d = make_counter2(10, 5)
    print(d())
    print(d())

    r = make_recorder()
    print(r(1))
    print(r(2))
    r2 = make_recorder()
    print(r2(9))
