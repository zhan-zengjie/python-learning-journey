# 交换列表首尾元素
def swap_first_last(lst):
    if len(lst) <= 1:
        return lst

    lst[0], lst[-1] = lst[-1], lst[0]
    return lst


li = [1, 2, 3]
li2 = ["a", "b", "c", "d", "e"]
li3 = [1]
li4 = []
print(swap_first_last(li))
print(swap_first_last(li2))
print(swap_first_last(li3))
print(swap_first_last(li4))
print(li)


# 交换列表中指定位置元素
def swap_elements_by_position(lst, pos1, pos2):
    if not (0 <= pos1 < len(lst)) or not (0 <= pos2 < len(lst)):
        print("提供的索引超出了列表的范围")
        return
    lst[pos1], lst[pos2] = lst[pos2], lst[pos1]
    return lst


li5 = [10, 20, 30, 40, 50]
li6 = [23, 65, 19, 90]

print(swap_elements_by_position(li5, 2, 4))
print(swap_elements_by_position(li6, 1, 3))
print(swap_elements_by_position(li5, 6, 4))
