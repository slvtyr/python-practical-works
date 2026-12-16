try:
    # Первые N чисел Фибоначчи и количество чётных.
    n = int(input("N: "))
    if n < 3:
        raise ValueError
    a, b = 1, 1
    count = 0
    for _ in range(n):
        print(a, end=" ")
        if a % 2 == 0:
            count += 1
        a, b = b, a + b
    print("\nКоличество чётных:", count)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
