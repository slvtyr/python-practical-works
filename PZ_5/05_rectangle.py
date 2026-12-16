from math import isfinite


def rectangle(a, b):
    # Возвращаем периметр и площадь.
    return 2 * (a + b), a * b


def main():
    try:
        a = float(input("Длина: "))
        b = float(input("Ширина: "))
        if not (isfinite(a) and isfinite(b) and a > 0 and b > 0):
            raise ValueError
        perimeter, area = rectangle(a, b)
        print("Периметр:", perimeter)
        print("Площадь:", area)
    except ValueError:
        print("Ошибка: стороны должны быть положительными числами.")


if __name__ == "__main__":
    main()
