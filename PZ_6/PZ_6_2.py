from math import isfinite


try:
    a = list(map(float, input("Элементы через пробел: ").split()))
    r = float(input("R: "))
    if len(a) < 2 or not all(isfinite(x) for x in a + [r]):
        raise ValueError
    # Сравниваем расстояние от суммы каждой пары до R.
    best = 0
    for i in range(1, len(a) - 1):
        if abs(a[i] + a[i + 1] - r) < abs(a[best] + a[best + 1] - r):
            best = i
    print("Исходный список:", a)
    print("Результирующий список:", a[best:best + 2])
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
