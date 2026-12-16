try:
    # Замена среза.
    a = ["ab", "ra", "ka", "da", "bra"]
    print("Исходный список:", a)
    a[0:2] = [10, 20]
    print("Результирующий список:", a)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
