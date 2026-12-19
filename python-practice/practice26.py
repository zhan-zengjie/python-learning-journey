# 统计列表中元素出现的次数
def count_occurrence(lis):
    my_dict = {}
    for i in lis:
        my_dict[i] = my_dict.get(i, 0) + 1
    for key, value in my_dict.items():
        print(f"{key}在列表中出现了{value}次")


li1 = [1, 2, 3, 4, 2, 2, 5, 2, 6]
count_occurrence(li1)


# 计算列表元素之积
def product_of_list(lst):
    result = 1
    for num in lst:
        result *= num
    return result


li = [1, 2, 3, 4]
li2 = [8, 3, 5, 7, 9]
print(f"列表li的个元素之积为{product_of_list(li)}")
print(f"列表li2的个元素之积为{product_of_list(li2)}")
