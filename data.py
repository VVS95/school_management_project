from models import School, SchoolClass, Student
from typing import Dict, Tuple
import pandas as pd


def load_data(file_path: str) -> 'School':
    """Завантажує та читає файл-CSV."""
    school = School()   # Об'єкт, до якого додаватимуться усі класи

    # Читання даних з файлу-CSV
    try:
        df = pd.read_csv(file_path)
    except Exception as e:
        print(f"Помилка: {e}")
        return school

    # Словник для зберігання об'єктів SchoolClass
    # Ключ: (паралель, вертикаль). Значення: об'єкт класу SchoolClass
    classes: Dict[Tuple[int, str], "SchoolClass"] = {}
        # Ітерація по всіх учнях у таблиці
    for index, row in df.iterrows():
        parallel = int(row["parallel"])
        vertical = str(row["vertical"])
        class_pv = (parallel, vertical)

        # Отримання об'єкта класу SchoolClass зі словника classes
        school_class = classes.get(class_pv)

        if school_class is None:
            # Створюється новий об'єкт, якщо об'єкт не знайдено
            school_class = SchoolClass(parallel=parallel, vertical=vertical)

            classes[class_pv] = school_class
            # Об'єкт класу додається у об'єкт school
            school.add_class(school_class)

        # Створення об'єкта student та додавання його до об'єкту school_class
        student = Student.from_series(row)
        school_class.add_student(student)


    total_students = school.total_students()
    print(f"Дані успішно завантажено. Загальна кількість учнів: {total_students}.")
    return school