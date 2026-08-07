food = input("Введите траты на еду: ")
transport = input("Введите траты на транспорт: ")
joy = input("Введите траты на развлечения: ")

print(f"Общая сумма: {float(food) + float(transport) + float(joy)}")
print(f"Среднее значение: {(float(food) + float(transport) + float(joy)) / 3}")