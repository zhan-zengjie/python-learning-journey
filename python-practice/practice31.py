# 随机生成
import random

# 生成0到1之间的随即小数 不包含1
random_number = random.random()
print(random_number)
# 生成一个介于0到5之间的随机整数，包含5
random_number2 = random.randint(0, 5)
print(random_number2)
# 从给定序列中随机取一个元素
lst1 = [1, 2, 3, 4, 5]
random_number3 = random.choice(lst1)
print(random_number3)
# 将给定列表的元素随机排序,原地修改，无返回值
random.shuffle(lst1)
print(lst1)
