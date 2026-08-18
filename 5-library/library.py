import sys

books = {
    "Pupa": "Petrov",
    "Lupa": "Petrov",
    "Tuta": "Ivanov",
    "Guta": "Sergeev"
}

method = sys.argv[1]
field = sys.argv[2]


def sort_books(field: str):
    if field == "book":
        sorted_books = sorted(books.items(), key=lambda row: row[0])

    elif field == "author":
        sorted_books = sorted(books.items(), key=lambda row: row[1])

    else:
        return "Такого поля для сортировки нет"

    return list(
        map(lambda row: f"{row[0]} — {row[1]}", sorted_books)
    )


def use_console_method(method: str, field: str):
    if method not in ("filter", "sort"):
        return "Такой метод не поддерживается"

    if method == "filter":
        filtered_books = filter(
            lambda row: row[1] == field,
            books.items()
        )

        return list(
            map(lambda row: f"{row[0]} — {row[1]}", filtered_books)
        )

    if method == "sort":
        return sort_books(field)


print(use_console_method(method, field))
    