original_text = input("Введите сообщение: ")
lenght_text = len(original_text)
print(f"Количество символов в строке: {lenght_text}")
print(f"Второй символ: {original_text[1]}")
print(f"Последний символ: {original_text[-1]}")
print(f"Первые 3 символа: {original_text[0:3]}")
print(f"Последние 3 символа: {original_text[-3:]}")
print("\u001b[35;1m")
print("\u001b[42m")
print(original_text)
print("\u001b[0m")
color_start = int(input("Введи начальный индекс: "))
color_end = int(input("Введи конечный индекс: "))
color_name = str(input("Введите цвет: "))
if color_name == "красный":
    colorized_text = original_text[:color_start] + "\u001b[31m" + original_text[color_start:color_end] + "\u001b[0m" + original_text[color_end:]
    print(colorized_text)
elif color_name == "синий":
    colorized_text = original_text[:color_start] + "\u001b[34m" + original_text[color_start:color_end] + "\u001b[0m" + original_text[color_end:]
    print(colorized_text)
else:
    colorized_text = original_text[:color_start] + "\u001b[32m" + original_text[color_start:color_end] + "\u001b[0m" + original_text[color_end:]
    print(colorized_text)
old_char = input("Введите символ который хотите заменить: ")
new_char = input(f"Введите символ нак оторый вы хотите заменить {old_char}: ")
modified_text = original_text.replace(old_char, new_char)
print("Текст после замены: " + modified_text)
even_chars = modified_text[::2]
odd_chars = modified_text[1::2]
print("Чётные символы: " + even_chars)
print("Нечётные символы: " + odd_chars)
reversed_text = modified_text[::-1]
print(f"Текст с перевернутым порядком {reversed_text}")
middle_index = len(original_text) // 2
swapped_text = original_text[middle_index:] + original_text[:middle_index]
print(f"Текст с заменами левой и правой части: {swapped_text}")