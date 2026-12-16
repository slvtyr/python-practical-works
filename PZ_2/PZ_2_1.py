try:
    number = int(input("Введите двузначное число: "))
    if not 10 <= abs(number) <= 99:
        raise ValueError
    # Выделяем десятки и единицы, сохраняя знак числа.
    tens, units = divmod(abs(number), 10)
    result = units * 10 + tens
    result *= -1 if number < 0 else 1
    print("Результат:", result)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
