# 数字猜谜游戏
import random
import time

target_number = random.randint(0, 99)
start_time = time.time()
print("欢迎来到数字猜谜游戏！")
print("我已经想好一个0到99之间的数字，你能猜到它是多少吗？")
while True:
    try:
        guess = int(input("请输入你的猜测:"))
    except ValueError:
        print("请输入一个有效数字！")
    else:
        if guess < target_number:
            print("你猜小了，再试一次吧！")
        elif guess > target_number:
            print("你猜大了，再试一次吧！")
        else:
            end_time = time.time()
            break
reaction_time = end_time - start_time
if reaction_time < 5:
    print(f"恭喜你猜对了！你的反应时间非常快，只用了{reaction_time:.2f}秒。")
elif reaction_time < 10:
    print(f"猜中了！你的反应时间不错，用了{reaction_time:.2f}秒。")
else:
    print(f"终于猜中了！你的反应时间是{reaction_time:.2f}秒，下次争取更快哦！")
