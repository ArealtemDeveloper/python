import sys

books = {
    "Pupa": "Petrov",
    "Lupa": "Petrov",
    "Tuta": "Ivanov",
    "Guta": "Sergeev"
}

class BooksProgrammError(Exception):
    pass

class BooksInvalidFieldParam(BooksProgrammError):
    pass

class BooksInvalidFilterName(BooksProgrammError):
    pass

method = sys.argv[1]
field = sys.argv[2]


def sort_books(field: str):
    if field == "book":
        sorted_books = sorted(books.items(), key=lambda row: row[0])

    elif field == "author":
        sorted_books = sorted(books.items(), key=lambda row: row[1])

    else:
        raise BooksInvalidFieldParam("Такого поля для сортировки нет")

    return list(
        map(lambda row: f"{row[0]} — {row[1]}", sorted_books)
    )


def use_console_method(method: str, field: str):
    if method not in ("filter", "sort"):
        raise BooksInvalidFieldParam("Такой метод не поддерживается")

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

try:
    result = use_console_method(method, field)
    print(result)
except BooksInvalidFieldParam as e:
    print(f"Ошибка: {e}")
except BooksInvalidFilterName as e:
    print(f"Ошибка: {e}")
    