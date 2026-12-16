def digit_sum(number):
    # Складываем цифры модуля числа.
    number = abs(number)
    total = 0
    while number > 0:
        total += number % 10
        number //= 10
    return total


def main():
    try:
        numbers = [int(input(f"Число {i}: ")) for i in range(1, 4)]
        sums = [digit_sum(number) for number in numbers]
        largest = max(sums)
        print("Наибольшая сумма цифр:", largest)
        for number, total in zip(numbers, sums):
            if total == largest:
                print("Число:", number)
    except ValueError:
        print("Ошибка: введите целые числа.")


if __name__ == "__main__":
    main()
