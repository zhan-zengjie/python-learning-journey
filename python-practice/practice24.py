# 打印菱形
def print_rhombus(rows):
    if rows % 2 == 0:
        print("行数必须是奇数！")
        return
    for i in range(1, rows, 2):
        spaces = " " * ((rows - i) // 2)
        stars = "*" * i
        print(spaces + stars)
    for i in range(rows, 0, -2):
        spaces = " " * ((rows - i) // 2)
        stars = "*" * i
        print(spaces + stars)


print_rhombus(3)
print_rhombus(5)
print_rhombus(4)
