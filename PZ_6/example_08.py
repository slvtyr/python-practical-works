import random


try:
    # Объединение отсортированных списков.
    a = sorted(random.randrange(20) for _ in range(5))
    b = sorted(random.randrange(20) for _ in range(5))
    print("A:", a)
    print("B:", b)
    print("C:", sorted(a + b))
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
