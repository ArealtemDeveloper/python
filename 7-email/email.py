# async def send_email(user: str) -> None:

# Имитация отправки письма пользователю:

# ждёт случайное время от 0.3 до 0.8 секунд
# печатает: "Email sent to {user}"
# async def send_bulk(users: list[str]) -> None:

# Должна:

# запустить send_email для каждого пользователя ПАРАЛЛЕЛЬНО
#  дождаться завершения всех отправок
# async def main() -> None:
# users = ["alice", "bob", "carol", "dave", "eve"]
# await send_bulk(users)

import asyncio
import random


async def send_email(user: str) -> None:
    delay = random.uniform(0.3, 0.8)

    await asyncio.sleep(delay)
    print(f"Email sent to {user}")

async def send_bulk(users: list[str]) -> None:
    tasks = [send_email(user) for user in users]
    await asyncio.gather(*tasks)

async def main() -> None:
    users = ["alice", "bob", "carol", "dave", "eve"]
    await send_bulk(users)

asyncio.run(main())