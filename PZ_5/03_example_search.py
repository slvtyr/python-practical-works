def search_figure(k):
    # Проверяем цифры десятков и единиц каждого числа.
    for number in range(10, 100):
        a, b = divmod(number, 10)
        if a == k or b == k:
            print(number, -number)


def main():
    while True:
        try:
            digit = int(input("Введите цифру от 0 до 9: "))
            if not 0 <= digit <= 9:
                raise ValueError
            break
        except ValueError:
            print("Ошибка: нужна цифра от 0 до 9.")
    search_figure(digit)


if __name__ == "__main__":
    main()
