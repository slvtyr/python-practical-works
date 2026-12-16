try:
    n = int(input("Число: "))
    # Остаток от деления определяет чётность.
    print(n / 4 if n % 2 == 0 else n * 5)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
