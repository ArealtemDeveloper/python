price = input("Введите цену: ")
discount = input("Введите процент скидки: ")

print(float(price) - (float(price) * float(discount) / 100))