# 交换字典的键与值
def swap_dict_keys_values(dct):
    my_dict = {}
    for key, value in dct.items():
        my_dict[value] = key
    return my_dict


original_dict = {"a": 1, "b": 2, "c": 3}
print(swap_dict_keys_values(original_dict))
