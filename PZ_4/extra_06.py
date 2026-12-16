try:
    # Количество нулей.
    n = int(input("N: "))
    if n <= 0:
        raise ValueError
    count = 0
    for _ in range(n):
        if float(input("Число: ")) == 0:
            count += 1
    print(count)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
