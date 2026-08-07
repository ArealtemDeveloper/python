user_age = input("Введите ваш возраст: ")
user_name = input("Введите ваше имя: ")

def get_year_word(years: int):
    if 11 <= years % 100 <= 14:
        return "лет"
    elif years % 10 == 1:
        return "год"
    elif 2 <= years % 10 <= 4:
        return "года"
    else:
        return "лет"

print(f"Привет, {user_name}! Тебе {user_age} {get_year_word(int(user_age))}")