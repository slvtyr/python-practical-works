from math import isfinite


def shift_right3(a, b, c):
    # Правый циклический сдвиг трёх значений.
    return c, a, b


try:
    for i in range(1, 3):
        print(f"Набор {i}:")
        a = float(input("A: "))
        b = float(input("B: "))
        c = float(input("C: "))
        if not all(isfinite(x) for x in (a, b, c)):
            raise ValueError
        a, b, c = shift_right3(a, b, c)
        print(f"Результат: A = {a:g}, B = {b:g}, C = {c:g}")
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
