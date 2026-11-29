def make_account(owner, balance=0):
    history = []

    def deposit(amount):
        if amount <= 0:
            print("金额必须大于 0")
            return
        nonlocal balance
        balance += amount
        print(f"{owner} 存入{amount}元,余额{balance}元")
        history.append(f"{owner} 存入{amount}元,余额{balance}元")

    def withdraw(amount):
        if amount <= 0:
            print("金额必须大于 0")
            return
        nonlocal balance
        if balance >= amount:
            balance -= amount
            print(f"{owner} 取出{amount}元,余额{balance}元")
            history.append(f"{owner} 取出{amount}元,余额{balance}元")
        else:
            print("余额不足")

    def get_balance():
        return balance

    def get_history():
        if len(history) == 0:
            print("暂无记录")
            return
        for record in history:
            print(record)

    return {
        "deposit": deposit,
        "withdraw": withdraw,
        "balance": get_balance,
        "history": get_history
    }


if __name__ == "__main__":
    a = make_account("张三", 100)
    a["deposit"](50)
    a["withdraw"](30)
    a["withdraw"](500)
    print(a["balance"]())
    a["history"]()

    b = make_account("李四")
    print(b["balance"]())
    print(a["balance"]())
    b["history"]()
