# 整数输入验证
def string_to_int():
    s = input("请输入一个整数:")
    try:
        return int(s)
    except ValueError:
        return "输入的不是有效整数"


print(string_to_int())


# 验证年龄
def verify_age(age):
    if age < 0 or age > 120:
        raise ValueError("年龄必须在0到120之间")
    return age


try:
    user_input = input("请输入年龄:")
    age = int(user_input)
    result = verify_age(age)
    print(f"验证通过，您的年龄是: {result}")
except ValueError as e:
    print(e)
