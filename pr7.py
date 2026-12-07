import re


def normalize_word(word: str) -> str:
    """Приводит слово (в том числе через дефис) к виду 'Слово' или 'Слово-Слово'."""
    return "-".join(part.capitalize() for part in word.split("-"))


def is_valid_word(word: str) -> bool:
    """Проверяет, что слово состоит только из букв и одиночных дефисов внутри слова."""
    # Разрешаем буквы (кириллица/латиница) и дефисы, но не в начале/конце и не подряд
    return bool(re.fullmatch(r"[а-яА-ЯёЁa-zA-Z]+(?:-[а-яА-ЯёЁa-zA-Z]+)*", word))


def process_fio_list(lines: list[str]) -> tuple[list[str], int]:
    valid_records = []
    error_count = 0

    for line in lines:
        # Убираем лишние пробелы по краям и между словами
        parts = line.strip().split()

        # Проверяем, что ровно 3 слова и каждое прошло проверку символов
        if len(parts) != 3 or not all(is_valid_word(p) for p in parts):
            error_count += 1
            continue

        surname, name, patronymic = (normalize_word(p) for p in parts)
        formatted = f"{surname} {name[0]}.{patronymic[0]}."
        valid_records.append(formatted)

    # Сортируем по фамилии (учитывая букву 'ё' корректно при желании, здесь стандартная сортировка)
    valid_records.sort(key=lambda x: x.split()[0].replace("Ё", "Е"))

    return valid_records, error_count


# --- Пример использования ---
raw_data = [
    "  иванов   ИВАН  иванович ",
    "петрова-водкина   анна   сергеевна",
    "Сидоров Пётр123 Алексеевич",  # Ошибка: цифры
    "Смирнов Алексей",  # Ошибка: нет отчества
    "  козлов   дмитрий   олег-ович ",
    "-Иванов Иван Иванович",  # Ошибка: дефис в начале
    "   ",  # Ошибка: пустая строка
]

sorted_fio, errors = process_fio_list(raw_data)

print(f"Количество ошибочных записей: {errors}")
print("Отсортированный список корректных ФИО:")
for item in sorted_fio:
    print(item)
