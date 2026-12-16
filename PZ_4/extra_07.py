try:
    # Числа от B до A и количество.
    a = int(input("A: "))
    b = int(input("B: "))
    if a >= b:
        raise ValueError
    count = 0
    for number in range(b, a - 1, -1):
        print(number)
        count += 1
    print("Количество:", count)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
