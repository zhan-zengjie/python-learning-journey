# 从指定范围随机选取3个不重复的数字
import random

start = int(input("请输入开始范围数字:"))
stop = int(input("请输入结尾范围数字:"))
random_sample = random.sample(range(start, stop + 1), 3)
print(random_sample)
# 遍历打印0-2999耗时计算
import time

start = time.time()
for i in range(3000):
    print(i)
end = time.time()
print(f"遍历从0 到 2999 的所有整数所消耗的时间为：{end - start}秒")
