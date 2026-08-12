expenses: list[float] = []


def add_expense(expenses: list[float], value: float):
    expenses.append(value)


def delete_expence(expenses: list[float], index: int):
    if 0 <= index < len(expenses):
        expenses.pop(index)


def get_total(expenses: list[float]):
    return sum(expenses)


def get_average(expenses: list[float]):
    if not expenses:
        return 0

    return sum(expenses) / len(expenses)


def print_report(expenses: list[float]):
    if not expenses:
        print("Расходов пока нет")
        return

    print("Список расходов:")

    for index, expense in enumerate(expenses):
        print(f"{index}. {expense}")


while True:
    print("\n1. Добавить расход")
    print("2. Удалить расход")
    print("3. Показать сумму расходов")
    print("4. Показать средний расход")
    print("5. Показать отчёт")
    print("6. Выход")

    choice = input("Выберите пункт: ")

    if choice == "1":
        value = float(input("Введите расход: "))
        add_expense(expenses, value)

    elif choice == "2":
        print_report(expenses)

        if expenses:
            index = int(input("Введите номер расхода: "))
            delete_expence(expenses, index)

    elif choice == "3":
        print(f"Сумма расходов: {get_total(expenses)}")

    elif choice == "4":
        print(f"Средний расход: {get_average(expenses)}")

    elif choice == "5":
        print_report(expenses)

    elif choice == "6":
        print("Выход из программы")
        break

    else:
        print("Неизвестный пункт меню")