import re

text = (
    "张三 电话 13812345678，李四 电话 15900001111。"
    "订单 A1029 于 2026-12-05 发货，金额 199.50 元。"
)

print(re.match("张三", text))
print(re.search("张三", text))
print(re.fullmatch("张三", text))

phones = re.findall(r"1[3-9]\d{9}", text)
print(phones)

dates = re.findall(r"\d{4}-\d{2}-\d{2}", text)
print(dates)

names = ["user_01", "张三同学", "ab", "a1234567890123"]
for name in names:
    print(bool(re.fullmatch(r"[a-zA-Z0-9_]{6,12}", name)))

desensitized = re.sub(r"(1[3-9]\d)\d{4}(\d{4})", r"\1****\2", text)
print(desensitized)
