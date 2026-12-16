try:
    # Деление членов прогрессии пополам и округление.
    n = int(input("Количество: "))
    if n <= 0:
        raise ValueError
    term = 1
    for _ in range(n):
        # Используем обычное округление Python до ближайшего целого.
        print(round(term / 2))
        term += 3
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
