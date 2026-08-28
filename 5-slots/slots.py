import sys


class User:
    def __init__(self, name: str, email: str, password: str) -> None:
        self.name = name 
        self.email = email
        self.password = password

class SlotUser:
    __slots__ = ('name', 'email', 'password')

    def __init__(self, name: str, email: str, password: str) -> None:
        self.name = name 
        self.email = email
        self.password = password

users: list[User] = []
slots_users: list[SlotUser] = []

for user in range(100000):
    users.append(User("Вася", "a@a.ru", '12345'))

for user in range(100000):
    slots_users.append(SlotUser("Вася", "a@a.ru", '12345'))


normal_size = (
    sys.getsizeof(users)
    + sum(
        sys.getsizeof(user) + sys.getsizeof(user.__dict__)
        for user in users
    )
)

slots_size = (
    sys.getsizeof(slots_users)
    + sum(
        sys.getsizeof(user)
        for user in slots_users
    )
)

print(sys.getsizeof(users))
print(sys.getsizeof(slots_users))
print(normal_size)
print(slots_size)