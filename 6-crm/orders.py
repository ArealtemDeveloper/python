# •    id — уникальный идентификатор (int).
# •    title — название заказа (строка).
# •    amount — сумма заказа (число с плавающей точкой).
# •    email — email клиента (строка).
# •    status — статус заказа (new, in_progress, done, cancelled).
# •    tags — множество тегов (set строк).
# •    created_at — дата и время создания (ISO 8601, UTC).
# •    due — дедлайн (строка в ISO 8601 или None).
# •    closed_at — дата и время закрытия заказа (ISO 8601, UTC или None).
from typing import TypedDict, Literal
from datetime import datetime

"""Модуль формирования построения и формирования заказа"""

class Order(TypedDict):
    id: int
    title: str
    amount: float
    email: str
    status: Literal["new", "in_progress", "done", "cancelled"]
    tags: set[str]
    created_at: datetime
    due: datetime | None
    closed_at: datetime | None

def create_order(
    id: int,
    title: str,
    amount: float,
    email: str,
    status: Literal["new", "in_progress", "done", "cancelled"],
    tags: set[str],
    created_at: datetime,
    due: datetime | None,
    closed_at: datetime | None
) -> Order:
    return {
        "id": id,
        "title": title,
        "amount": amount,
        "email": email,
        "status": status,
        "tags": tags,
        "created_at": created_at,
        "due": due,
        "closed_at": closed_at
    }

def list_orders():
    pass

def edit_order():
    pass

def remove_order():
    pass
