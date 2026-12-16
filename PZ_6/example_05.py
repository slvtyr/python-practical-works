try:
    # Сумма, минимум и максимум пяти чисел.
    a = [int(input("Число: ")) for _ in range(5)]
    print("Исходный список:", a)
    print("Сумма:", sum(a))
    print("Минимум:", min(a))
    print("Максимум:", max(a))
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
