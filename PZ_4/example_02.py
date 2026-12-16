try:
    n = int(input("Количество: "))
    if n <= 0:
        raise ValueError
    term = 1
    for _ in range(n):
        print(term)
        # Разность прогрессии равна трём.
        term += 3
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
