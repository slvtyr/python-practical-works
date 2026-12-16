try:
    a = int(input("A: "))
    b = int(input("B: "))
    # Изменяем сумму на указанную величину.
    s = a + b
    print(s + 1 if s % 5 == 0 else s - 2)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
