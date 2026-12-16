def sum_series():
    # Сумма и счётчик являются локальными переменными.
    total = 0
    for number in range(1, 61):
        total += number
    return total


print("Сумма чисел от 1 до 60:", sum_series())
