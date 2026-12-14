class Account:
    def __init__(self, name, balance):
        self.__name = name
        self.__balance = balance

    def deposit(self, money):
        if money > 0:
            self.__balance += money
            print(f"存款成功，存入 {money}")
        else:
            print("存款金额无效")

    def withdraw(self, money):
        if money > 0 and self.__balance >= money:
            self.__balance -= money
            print(f"取款成功，取出 {money}")
        else:
            print("取款失败")

    def get_balance(self):
        return self.__balance

    def show(self):
        print(f"账户：{self.__name}，余额：{self.__balance}")


acc = Account("小明", 1000)
acc.show()
acc.deposit(200)
acc.withdraw(500)
print("当前余额：", acc.get_balance())