# 12-14 OOP 复习 —— 闭卷重写通讯录（规则：不许打开 own04.py 参考）

import json


class AddressBook:
    def __init__(self):
        # TODO: 用字典存「姓名 -> 电话」。想想：为什么必须挂到 self 上？
        self.contacts = {}

    def add(self, name, phone):
        # TODO: 姓名已存在 → 不覆盖、返回 False；成功 → True
        if name in self.contacts:
            return False
        self.contacts[name] = phone
        return True

    def find(self, name):
        # TODO: 找到返回电话；找不到返回 None
        return self.contacts.get(name)

    def delete(self, name):
        # TODO: 删成功返回 True；本来没有返回 False
        if name in self.contacts:
            self.contacts.pop(name)
            return True
        return False

    def show_all(self):
        # TODO: 按姓名排序打印，每行「姓名 电话」
        for name, phone in sorted(self.contacts.items()):
            print(name, phone)

    def save(self, path="contacts.json"):
        # TODO: 存成 JSON 文件（中文不转义、缩进 2）
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.contacts, f, ensure_ascii=False, indent=2)

    def load(self, path="contacts.json"):
        # TODO: 读回 JSON，文件不存在就保持空字典；只捕 FileNotFoundError
        try:
            with open(path, "r", encoding="utf-8") as f:
                self.contacts = json.load(f)
        except FileNotFoundError:
            return


if __name__ == "__main__":
    # TODO: 按需求造测试：3 个联系人 → save → 另造一个 AddressBook 对象 → load → 内容一致
    # 验收锚点：
    #   - 重复 add「张三」第二次返回 False，电话仍是第一次的
    #   - find("赵六") 返回 None
    #   - show_all 输出按姓名排序
    #   - save 后 json 文件里中文直接可读（王五），不是转义码
    a = AddressBook()
    a.add("王五", 1339292912)
    a.add("张三", 1339292911)
    print(a.add("张三", 1339292913))
    a.add("李四", 1339292914)
    print(a.find("赵六"))
    a.save()
    b = AddressBook()
    b.load()
    print(b.contacts)
    print(a.contacts)
    a.show_all()
