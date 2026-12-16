from math import isfinite


try:
    a = float(input("A: "))
    n = int(input("N: "))
    if not isfinite(a) or n <= 0:
        raise ValueError
    # Умножаем результат на A ровно N раз.
    result = 1.0
    for _ in range(n):
        result *= a
        if not isfinite(result):
            raise OverflowError
    print("Результат:", result)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
