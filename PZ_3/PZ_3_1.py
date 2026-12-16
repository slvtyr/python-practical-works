try:
    a = int(input("A: "))
    b = int(input("B: "))
    c = int(input("C: "))
    # Достаточно выполнения одного условия.
    if a > 0 or b > 0 or c > 0:
        print("TRUE")
    else:
        print("FALSE")
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
