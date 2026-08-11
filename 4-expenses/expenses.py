initial_price = input("Введите сумму: ").strip().lower()

def leave():
    print("Некорректный формат суммы")
    exit()

if 'руб' not in initial_price:
    leave()

price_splitted_by_rub = initial_price.split('руб', 1)

rubles_part = price_splitted_by_rub[0].strip()
kopecks_part = price_splitted_by_rub[1].strip()

if not rubles_part.isdigit():
    leave()

rubles = int(rubles_part)

if not kopecks_part:
    kopecks = 0
else:
    if 'коп' not in kopecks_part:
        leave()

    kopecks_splitted = kopecks_part.split('коп', 1)

    kopecks_value = kopecks_splitted[0].strip()
    after_kopecks = kopecks_splitted[1].strip()

    if not kopecks_value.isdigit():
        leave()

    if after_kopecks:
        leave()

    kopecks = int(kopecks_value)

    if kopecks > 99:
        leave()

print(f"{rubles}.{kopecks:02d} ₽")