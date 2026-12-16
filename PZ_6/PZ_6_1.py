try:
    a = list(map(int, input("Введите элементы через пробел: ").split()))
    # Номерам 2, 4, ... соответствуют индексы 1, 3, ...
    result = a[1::2] + a[::2]
    print("Исходный список:", a)
    print("Результирующий список:", result)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
