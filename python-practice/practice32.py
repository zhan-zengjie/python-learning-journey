# 随机生成验证码
import string
import random

length = int(input("请输入你想要的验证码长度:"))
characters = string.ascii_letters + string.digits
verify_code = ""
for i in range(length):
    verify_code += random.choice(characters)
print(f"生成的验证码是:{verify_code}")
