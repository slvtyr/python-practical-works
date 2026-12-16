import random


try:
    # Заполнение списка случайными числами.
    a = []
    for _ in range(10):
        a.append(random.randint(0, 100))
    print("Результирующий список:", a)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
