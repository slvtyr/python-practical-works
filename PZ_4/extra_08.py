try:
    # Сумма от A до B.
    a = int(input("A: "))
    b = int(input("B: "))
    if a >= b:
        raise ValueError
    total = 0
    for number in range(a, b + 1):
        total += number
    print(total)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
