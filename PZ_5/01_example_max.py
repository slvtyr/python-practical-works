def max2(a, b):
    # Возвращаем большее из двух чисел.
    return a if a > b else b


def max3(a, b, c):
    return max2(a, max2(b, c))


def main():
    try:
        a = int(input("Первое число: "))
        b = int(input("Второе число: "))
        c = int(input("Третье число: "))
        print("Максимальное число:", max3(a, b, c))
    except ValueError:
        print("Ошибка: введите целые числа.")


if __name__ == "__main__":
    main()
