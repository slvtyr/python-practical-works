try:
    # Количество чётных из четырёх.
    count = 0
    for _ in range(4):
        if int(input("Число: ")) % 2 == 0:
            count += 1
    print(count)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
