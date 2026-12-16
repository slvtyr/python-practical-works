import random


def print_list(values):
    for i in range(0, len(values), 10):
        print(*values[i:i + 10])


try:
    # Сто случайных чисел и сортировка.
    a = [round(random.random(), 2) for _ in range(100)]
    print("Исходный список:")
    print_list(a)
    a.sort()
    print("Результирующий список:")
    print_list(a)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
