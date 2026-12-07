def add_student(students, zachetka, name, group):
    """
    Добавляет нового студента в словарь с пустым словарём оценок.

    Параметры:
        students (dict): Словарь с данными студентов.
        zachetka (str): Номер зачётной книжки.
        name (str): Имя студента.
        group (str): Номер группы.

    Возвращаемое значение:
        None
    """
    if zachetka in students:
        print(f"Ошибка: студент с зачёткой '{zachetka}' уже существует.")
        return

    students[zachetka] = {
        "name": name,
        "group": group,
        "grades": {}
    }
    print(f"Студент {name} (зачётка {zachetka}) успешно добавлен.")


def add_grade(students, zachetka, subject, grade):
    """
    Добавляет или обновляет оценку студента по указанному предмету.

    Параметры:
        students (dict): Словарь с данными студентов.
        zachetka (str): Номер зачётной книжки.
        subject (str): Название предмета.
        grade (int): Оценка (целое число от 2 до 5).

    Возвращаемое значение:
        None
    """
    if zachetka not in students:
        print(f"Ошибка: студент с зачёткой '{zachetka}' не найден.")
        return

    if not (isinstance(grade, int) and 2 <= grade <= 5):
        print(f"Ошибка: некорректная оценка '{grade}'. Допустимы целые числа от 2 до 5.")
        return

    students[zachetka]["grades"][subject] = grade
    print(f"Оценка {grade} по предмету '{subject}' выставлена студенту {students[zachetka]['name']}.")


def average_grade(students, zachetka):
    """
    Вычисляет средний балл студента по всем предметам.

    Параметры:
        students (dict): Словарь с данными студентов.
        zachetka (str): Номер зачётной книжки.

    Возвращаемое значение:
        float или None: Средний балл студента, либо None, если студент не найден или у него нет оценок.
    """
    student = students.get(zachetka)
    if student is None:
        return None

    grades = student.get("grades", {})
    if not grades:
        return None

    return sum(grades.values()) / len(grades)


def best_students(students):
    """
    Формирует список имён студентов со средним баллом не ниже 4.5.

    Параметры:
        students (dict): Словарь с данными студентов.

    Возвращаемое значение:
        list: Список имён (str) отличников.
    """
    result = []
    for zachetka, info in students.items():
        avg = average_grade(students, zachetka)
        if avg is not None and avg >= 4.5:
            result.append(info["name"])
    return result


# --- Блок демонстрации ---
if __name__ == "__main__":
    # Создание исходного словаря
    students = {
        "12345": {
            "name": "Иванов",
            "group": "ИВТ-1",
            "grades": {"Математика": 5, "Физика": 4}
        },
        "12346": {
            "name": "Петров",
            "group": "ИВТ-2",
            "grades": {"Математика": 3, "Информатика": 5}
        }
    }

    print("=== 1. Проверка add_student ===")
    add_student(students, "12347", "Сидоров", "ИВТ-1")  # Успешное добавление
    add_student(students, "12345", "Козлов", "ИВТ-3")  # Ошибка: дубликат зачётки
    print()

    print("=== 2. Проверка add_grade ===")
    add_grade(students, "12347", "Математика", 5)  # Добавление новой оценки
    add_grade(students, "12347", "Физика", 5)  # Добавление второй оценки
    add_grade(students, "12345", "Физика", 5)  # Обновление существующей оценки (было 4, стало 5)
    add_grade(students, "99999", "История", 4)  # Ошибка: несуществующий студент
    print()

    print("=== 3. Проверка average_grade ===")
    print(f"Средний балл Иванова (12345): {average_grade(students, '12345')}")
    print(f"Средний балл Петрова (12346): {average_grade(students, '12346')}")
    print(f"Средний балл Сидорова (12347): {average_grade(students, '12347')}")

    # Добавим студента без оценок для проверки граничного случая
    add_student(students, "12348", "Смирнов", "ИВТ-2")
    print(f"Средний балл Смирнова (без оценок): {average_grade(students, '12348')}")
    print(f"Средний балл несуществующего (00000): {average_grade(students, '00000')}")
    print()

    print("=== 4. Проверка best_students ===")
    print("Студенты со средним баллом >= 4.5:", best_students(students))
