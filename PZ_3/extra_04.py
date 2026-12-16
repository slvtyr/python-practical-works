try:
    n = int(input("Число: "))
    # Проверяем знак.
    print(n + 20 if n > 0 else n - 5)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
