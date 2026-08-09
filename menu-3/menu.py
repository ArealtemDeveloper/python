dish = input("Введите категорию. Напиток, суп или десерт? ")
error: bool = False
chosen_dish: str = ""

class Dish:
    def __init__(self, title: str, price: float):
        self.title = title
        self.price = price

def map_dish(dish: str):
    match dish:
        case "борщ":
            return 100
        case "щи":
            return 79
        case "суп-пюре":
            return 132
        case "чай":
            return 12
        case "кофе":
            return 22
        case "сок":
            return 48
        case "торт":
            return 140
        case "мороженое":
            return 63
        case "фрукты":
            return 45
        case _:
            return None


def get_dish_info(title: str):
    price = map_dish(title.lower())

    if price is None:
        return "Не найден продукт"

    dish_info = Dish(title, price)

    return dish_info.price

if dish.lower() == "суп":
    chosen_dish = input("Какой суп вам бы хотелось. Борщ, щи или суп-пюре? ")
elif dish.lower() == "напиток":
    chosen_dish = input("Какой напиток вам бы хотелос? Чай, кофе или сок? ")
elif dish.lower() == "десерт":
    chosen_dish = input("Какой десерт вам бы хотелось. Торт, мороженое или фрукты? ")
else:
    error = True
    print("Категория не найдена")

if not error and chosen_dish:
    print(get_dish_info(chosen_dish))

