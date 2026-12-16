try:
    a = float(input("A: "))
    b = float(input("B: "))
    # Выбираем множитель по знаку произведения.
    p = a * b
    print(p * 8 if p < 0 else p * 1.5)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
