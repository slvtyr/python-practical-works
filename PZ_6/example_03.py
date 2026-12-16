try:
    # Сортировка списка.
    a = [1, 4, 2, 8, 1]
    print("Исходный список:", a)
    a.sort()
    print("Результирующий список:", a)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
