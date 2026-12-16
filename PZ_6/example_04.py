try:
    # Обратный порядок.
    a = [1, 3, 5, 7]
    print("Исходный список:", a)
    a.reverse()
    print("Результирующий список:", a)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
