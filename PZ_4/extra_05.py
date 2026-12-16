try:
    # Среднее арифметическое N чисел.
    n = int(input("N: "))
    if n <= 0:
        raise ValueError
    total = 0
    for _ in range(n):
        total += float(input("Число: "))
    print(total / n)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
