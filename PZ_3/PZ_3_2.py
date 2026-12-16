try:
    year = int(input("Введите год: "))
    if year <= 0:
        raise ValueError
    # Учитываем особое правило для вековых годов.
    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
        days = 366
    else:
        days = 365
    print("Количество дней:", days)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
