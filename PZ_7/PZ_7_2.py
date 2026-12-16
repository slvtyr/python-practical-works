from unicodedata import category


try:
    text = input("Введите предложение: ")
    # Знаки препинания заменяем пробелами, затем выделяем слова.
    cleaned = "".join(
        " " if category(char).startswith("P") else char
        for char in text
    )
    words = cleaned.split()
    longest = max(words, key=len, default="")
    print("Исходная строка:", text)
    print("Самое длинное слово:", longest or "Слов нет")
except (ValueError, OverflowError):
    print("Ошибка: проверьте введённые данные.")
