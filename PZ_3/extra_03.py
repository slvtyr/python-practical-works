try:
    n = int(input("Двузначное число: "))
    if not 10 <= abs(n) <= 99:
        raise ValueError
    # Сумма цифр берётся без знака.
    a, b = divmod(abs(n), 10)
    print(n + 2 if (a + b) % 2 == 0 else n - 2)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
