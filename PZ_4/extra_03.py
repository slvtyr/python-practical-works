try:
    # Квадраты и кубы чисел от 2 до 5.
    for n in range(2, 6):
        print(n, n ** 2, n ** 3)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
