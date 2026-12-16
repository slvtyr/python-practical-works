try:
    a, b, c = (int(input("Число: ")) for _ in range(3))
    count = 0
    for number in (a, b, c):
        if number > 0:
            count += 1
    print("Количество положительных:", count)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
