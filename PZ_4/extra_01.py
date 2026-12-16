try:
    # Сумма и количество отрицательных из четырёх.
    total = count = 0
    for _ in range(4):
        n = float(input("Число: "))
        if n < 0:
            total += n
            count += 1
    print("Сумма:", total, "Количество:", count)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
