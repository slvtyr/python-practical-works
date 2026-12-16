try:
    text = input("Введите строку: ")
    count = 0
    # Проверяем каждый символ строки.
    for char in text:
        if char.isdigit():
            count += 1
    print("Исходная строка:", text)
    print("Строка из цифр:", "".join(c for c in text if c.isdigit()))
    print("Количество цифр:", count)
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
