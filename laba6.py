with open("F.txt", "r", encoding="utf-8") as file_f:
    text = file_f.read()

max_spaces = 0      # Максимальная длина группы пробелов
current_spaces = 0  # Текущая длина группы пробелов
end_index = 0       # Индекс символа, с которого нужно начать запись

# Проходим по каждому символу строки с его индексом
for i, char in enumerate(text):
    if char == " ":
        current_spaces += 1
        # Используем строгое неравенство (>), чтобы при равной длине
        # запоминалась именно ПЕРВАЯ из самых длинных групп
        if current_spaces > max_spaces:
            max_spaces = current_spaces
            end_index = i + 1  # Запоминаем позицию сразу ПОСЛЕ пробела
    else:
        current_spaces = 0     # Сбрасываем счетчик, если встретился другой символ

# Если пробелов не было вообще (max_spaces == 0), end_index останется равным 0,
# и срез text[0:] вернет всю строку целиком.
result = text[end_index:]

# Записываем результат в файл G.txt
with open("G.txt", "w", encoding="utf-8") as file_g:
    file_g.write(result)

print("Обработка завершена! Результат записан в G.txt.")
