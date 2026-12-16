try:
    n = int(input("Введите N: "))
    if n <= 1:
        raise ValueError
    k = 0
    total = 0
    # Накапливаем сумму до достижения N.
    while total < n:
        k += 1
        total += k
    print("K:", k)
    print("Сумма:", total)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
