from typing import Literal


from typing import Literal


def limit_args(max_value: int, mode: Literal["clip", "error"]):
    def decorator(func):
        def wrapper(*args, **kwargs):
            new_args = []

            for arg in args:
                if arg > max_value:
                    if mode == "error":
                        raise ValueError("Превышено значение элемента")

                    if mode == "clip":
                        new_args.append(max_value)
                else:
                    new_args.append(arg)

            return func(*new_args, **kwargs)

        return wrapper

    return decorator


@limit_args(max_value=10, mode="clip")
def multiply(a, b):
    return a * b


print(multiply(2, 3))       # 6
print(multiply(100, 3))     # 30
print(multiply(2, 100))     # 20
print(multiply(100, 200))   # 100