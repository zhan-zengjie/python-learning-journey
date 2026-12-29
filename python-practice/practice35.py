# 时间字符串转时间戳
import time

a1 = "2025-4-10 23:40:00"
time_array = time.strptime(a1, "%Y-%m-%d %H:%M:%S")  # 转换成时间元组
print(time_array)
timestamp = int(time.mktime(time_array))
print(timestamp)  # 再转成时间戳
a2 = "2025/4/10 23:40:00"
time_array = time.strptime(a2, "%Y/%m/%d %H:%M:%S")
timestamp = int(time.mktime(time_array))
print(timestamp)
