try:
    a = int(input("A: "))
    b = int(input("B: "))
    if a >= b:
        raise ValueError
    count = 0
    # Включаем обе границы.
    while a <= b:
        print(a)
        a += 1
        count += 1
    print("Количество:", count)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
