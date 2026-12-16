def count_digits(number):
    # Модуль исключает знак минус из подсчёта.
    number = abs(number)
    count = 1
    while number >= 10:
        number //= 10
        count += 1
    return count


def main():
    try:
        number = int(input("Введите целое число: "))
        print("Количество цифр:", count_digits(number))
    except ValueError:
        print("Ошибка: введите целое число.")


if __name__ == "__main__":
    main()
