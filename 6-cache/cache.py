from typing import TypeVar, Generic
from dataclasses import dataclass, field

T = TypeVar("T")
R = TypeVar("R")

@dataclass
class Cache(Generic[T, R]):
    pool: dict[T, R] = field(default_factory=dict[T,R])
    def set(self, key: T, value: R):
        self.pool[key] = value

    def get(self, key: T):
        return self.pool.get(key, None)

    def keys(self):
        return list(self.pool.keys())

    def values(self):
        return list(self.pool.values())


hits = Cache[str, int]()
hits.set("home", 10)
hits.set("about", 3)
x = hits.get("home")        # x: int | None
paths = hits.keys()         # list[str]
counts = hits.values()      # list[int]

print(paths)
print(counts)

# hits.set("contacts", "5")   # ❌ ошибка типов
# hits.get(123)               # ❌ ошибка типов