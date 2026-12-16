try:
    # Количество членов прогрессии 1, 4, 7, … между 10 и 30.
    term = 1
    count = 0
    while term < 30:
        if term > 10:
            count += 1
        term += 3
    print(count)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
