from typing import Literal


def limit_args(max_value: int, mode: Literal["clip", "error"]):
    def decorator(func):
        def wrapper(*args, **kwargs):
            if mode == "error" and (
                args[0] > max_value or args[1] > max_value
            ):
                raise ValueError("Превышено значение элемента")

            elif mode == "clip" and (
                args[0] > max_value or args[1] > max_value
            ):
                if args[0] > max_value and args[1] <= max_value:
                    return func(max_value, args[1], **kwargs)

                elif args[1] > max_value and args[0] <= max_value:
                    return func(args[0], max_value, **kwargs)

                else:
                    return func(max_value, max_value, **kwargs)

            return func(*args, **kwargs)

        return wrapper

    return decorator


@limit_args(max_value=10, mode="clip")
def multiply(a, b):
    return a * b


print(multiply(2, 3))       # 6
print(multiply(100, 3))     # 30
print(multiply(2, 100))     # 20
print(multiply(100, 200))   # 100