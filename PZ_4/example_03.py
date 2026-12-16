try:
    n = int(input("N: "))
    if n < 0:
        raise ValueError
    result = 1
    # Для нуля результат остаётся равным единице.
    while n > 0:
        result *= n
        n -= 1
    print(result)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
