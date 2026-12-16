try:
    a = list(map(int, input("Элементы через пробел: ").split()))
    k = int(input("K: "))
    if not 1 < k < len(a):
        raise ValueError
    # Сохраняем исходную длину, дополняя список нулями.
    result = a[k:] + [0] * k
    print("Исходный список:", a)
    print("Результирующий список:", result)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
