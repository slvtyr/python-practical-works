def count_int(k):
    # Знак не является цифрой; у нуля одна цифра.
    k = abs(k)
    count = 1
    while k >= 10:
        k //= 10
        count += 1
    return count


def main():
    while True:
        try:
            number = int(input("Введите целое число: "))
            break
        except ValueError:
            print("Ошибка: введите целое число.")
    print("Количество цифр:", count_int(number))


if __name__ == "__main__":
    main()
