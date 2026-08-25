# Нужно реализовать класс BankAccount, описывающий банковский счёт простого вида. У счёта должны быть:

#     владелец счёта (строка, имя);
#     номер счёта (строка или число);
#     текущий баланс (число, не может быть отрицательным);
# При создании счёта баланс может задаваться, а если не задан — считается 0.

# Класс BankAccount должен уметь:

# Создавать новый счёт в конструкторе init
# deposit(amount) — пополнение счёта на сумму amount.
# withdraw(amount) — снятие денег со счёта. Нельзя уйти в минус.
# transferto(otheraccount, amount) — перевод денег на другой счёт BankAccount.
# info() — возвращать строку с краткой информацией о счёте
# @classmethod def getaccountscreated(cls) — возвращает количество созданных счетов.

class BankAccount:
    accounts_counter: int = 0

    def __init__(self, name: str, requisite: str | int, balance: float = 0):
        self.name = name
        self.requisite = requisite
        self.balance = balance
        BankAccount.accounts_counter += 1

    def deposit(self, amount: float):
        self.balance += amount

    def withdraw(self, amount: float):
        if self.balance < amount:
            print("Недостаточно средств для совершения операции")
            return

        self.balance -= amount

    def transfer_to(self, otheraccount: BankAccount, amount: float):
        if self.balance < amount:
            print("Недостаточно средств для совершения операции")
            return

        self.withdraw(amount)
        otheraccount.deposit(amount)

    def info(self):
        return f"Владелец счета - {self.name}, Номер счета - {self.requisite}, Остаток на счете - {self.balance}"

    @classmethod
    def get_accounts_created(cls):
        return cls.accounts_counter


bankAcc1 = BankAccount("Саша", "123123123", 23.2)
bankAcc2 = BankAccount("Петя", 2232111, 148120.22)

bankAcc1.deposit(100)
print(bankAcc1.info())
bankAcc1.withdraw(200)

bankAcc2.transfer_to(bankAcc1, 600)
print(bankAcc2.info())
print(bankAcc1.info())

print(BankAccount.get_accounts_created())