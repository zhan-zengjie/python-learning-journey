# 绘制螺旋形圆圈图案
from tkinter import *

canvas = Canvas(width=500, height=400)
canvas.pack(expand=True, fill=BOTH)
k = 1
j = 1
for i in range(26):
    canvas.create_oval(250 - k, 200 - k, 250 + k, 200 + k, width=1)
    k += j
    j += 0.3
mainloop()
