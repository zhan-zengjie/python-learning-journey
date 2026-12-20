# 翻转头尾并拼接字符串
def rotate_and_concat(s, d):
    if d > len(s):
        print("截取数量不能大于字符串的长度")
        return
    head_flipped = s[:d][::-1]
    head_remaining = s[d:]
    head_result = head_flipped + head_remaining
    tail_flipped = s[-d:][::-1]
    tail_remaining = s[:-d]
    tail_result = tail_remaining + tail_flipped
    print(f"头部切片翻转并拼接后为:{head_result}")
    print(f"尾部切片翻转并拼接后为:{tail_result}")


input_string = "Runoob"
num_chars = 2
rotate_and_concat(input_string, num_chars)
rotate_and_concat(input_string, 10)
