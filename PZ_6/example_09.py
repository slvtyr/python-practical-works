import random


try:
    # Среднее элементов от K до N.
    n = int(input("Размер: "))
    if n <= 0:
        raise ValueError
    a = [random.randint(1, 2) for _ in range(n)]
    b = [sum(a[k:]) / (n - k) for k in range(n)]
    print("Исходный список:", a)
    print("Результирующий список:", b)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
