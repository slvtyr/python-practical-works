import random


try:
    # Увеличение чётных на последнее чётное.
    n = int(input("Размер: "))
    if n <= 0:
        raise ValueError
    a = [random.randint(-100, 100) for _ in range(n)]
    print("Исходный список:", a)
    # Если чётных нет, список не изменится.
    last = next((x for x in reversed(a) if x % 2 == 0), 0)
    b = [x + last if x % 2 == 0 else x for x in a]
    print("Результирующий список:", b)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
