try:
    a, b, c = (float(input("Число: ")) for _ in range(3))
    # Проверяем строгое возрастание или убывание.
    if a < b < c or a > b > c:
        a, b, c = 2 * a, 2 * b, 2 * c
    else:
        a, b, c = -a, -b, -c
    print(a, b, c)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
