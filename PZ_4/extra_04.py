try:
    # Сумма факториалов от 1 до N.
    n = int(input("N: "))
    if n <= 1:
        raise ValueError
    factorial = 1
    total = 0
    for i in range(1, n + 1):
        factorial *= i
        total += factorial
    print(total)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
