# 延时操作
import time

print(time.strftime("%Y-%m-%d %H:%M:%S", time.localtime()))
time.sleep(1)
print(time.strftime("%Y-%m-%d %H:%M:%S", time.localtime()))

# 简单秒表
print("按下回车开始及时，中断程序则停止计时")
input("准备...")
start_time = time.time()
print("开始计时...")
try:
    while True:
        elapsed_time = time.time() - start_time
        print(f"\r计时：{elapsed_time:.0f}秒", end="")
        time.sleep(1)
except KeyboardInterrupt:
    end_time = time.time()
    total_time = round(end_time - start_time, 2)
    print(f"\n计时结束，总共时间为：{total_time}秒")
