# 时间处理
import time

current_timestamp = time.time()
print(current_timestamp)

current_time_str = time.ctime()
print(current_time_str)

specified_time_str = time.ctime(1717102524)
print(specified_time_str)

current_local_time = time.localtime()
print(current_local_time)

specified_local_time = time.localtime(1717102524)
print(specified_local_time)

current_utc_time = time.gmtime()
print(current_utc_time)

specified_utc_time = time.gmtime(1717102524)
print(specified_utc_time)

local_formatted_time_string = time.asctime(time.localtime())
print(local_formatted_time_string)
