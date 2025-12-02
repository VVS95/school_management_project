from typing import List, Dict, Tuple
from abc import ABC, abstractmethod
import pandas as pd

# Учень
class Student:
    def __init__(self, name:str, last_name:str,patronymic: str, birth_year: int, gender: str, avg_grade: float):
        self.name = name                # Ім'я
        self.last_name = last_name      # Прізвище
        self.patronymic = patronymic    # По батькові
        self.birth_year = birth_year    # Рік народження
        self.gender = gender            # Стать
        self.avg_grade = avg_grade      # Середня оцінка
        self.class_name = None          # Назва класу, до якого належить учень

    def get_full_name(self):
        """Повертає ПІБ учня."""
        return f"{self.last_name} {self.name} {self.patronymic}"

    @classmethod
    def from_series(cls, row: pd.Series) -> "Student":
        """Створює об'єкт Student з рядка Pandas."""
        return cls(
            name=row["name"],
            last_name=row["last_name"],
            patronymic=row["patronymic"],
            birth_year=int(row["birth_year"]),
            gender=row["gender"],
            avg_grade=float(row["avg_grade"]),
        )

# Працівник
class Worker(ABC):
    def __init__(self, name: str, last_name: str, patronymic: str, birth_year: int, gender: str, position: str, base_salary: float) -> None:
        self.name = name
        self.last_name = last_name
        self.patronymic = patronymic
        self.birth_year = birth_year
        self.gender = gender
        self.position = position        # Посада
        self.base_salary = base_salary  # Базова ставка зарплати
        self.final_salary = 0.0         # Зарплата

    def get_full_name(self):
        """Повертає ПІБ працівника."""
        return f"{self.last_name} {self.name} {self.patronymic}"

    @abstractmethod
    def calculate_salary(self):
        """Абстрактний метод: реалізація у всіх нащадках."""
        pass

    def get_salary_info(self) -> Dict[str, any]:
        """Повертає загальну інформацію про працівника та його зарплату."""
        return {
            "ПІБ": self.get_full_name(),
            "Посада": self.position,
            "Базова ставка": self.base_salary,
            "Зарплата": self.final_salary
        }

class Director(Worker):
    def __init__(self, name: str, last_name: str, patronymic: str, birth_year: int, gender: str, base_salary: float, teaching_experience: int, management_experience: int):

        super().__init__(name, last_name, patronymic, birth_year, gender, position="Директор", base_salary=base_salary, )
        self.teaching_experience = teaching_experience      # Педагогічний стаж
        self.management_experience = management_experience  # Стаж керування

    def calculate_salary(self):
        """Повертає зарплату: базова ставка + бонус (базова ставка * педагогічний стаж / 50 + стаж керування * 500)."""
        bonus = (self.base_salary * self.teaching_experience / 50) + (self.management_experience * 500)
        salary = self.base_salary + bonus
        self.final_salary = round(salary, 2)
        return self.final_salary

    def get_salary_info(self) -> Dict[str, any]:
        info = super().get_salary_info()
        info["Педагогічний стаж"] = self.teaching_experience
        info["Стаж керування"] = self.management_experience
        return info

class Teacher(Worker):
    def __init__(self, name: str, last_name: str, patronymic: str, birth_year: int, gender: str, base_salary: float, teaching_experience: int):

        super().__init__(name, last_name, patronymic, birth_year, gender, position="Вчитель", base_salary=base_salary)
        self.teaching_experience = teaching_experience  # Педагогічний стаж

    def calculate_salary(self):
        """Повертає зарплату: базова ставка + бонус (базова ставка * педагогічний стаж / 30)."""
        bonus = (self.base_salary * self.teaching_experience) / 30
        salary = self.base_salary + bonus
        self.final_salary = round(salary, 2)
        return self.final_salary

    def get_salary_info(self) -> Dict[str, any]:
        info = super().get_salary_info()
        info["Педагогічний стаж"] = self.teaching_experience
        return info

class Guard(Worker):
    def __init__(self, name: str, last_name: str, patronymic: str, birth_year: int, gender: str, base_salary: float, work_experience: int):
        super().__init__(name, last_name, patronymic, birth_year, gender, position="Охоронець", base_salary=base_salary)
        self.work_experience = work_experience  # Загальний досвід роботи

    def calculate_salary(self):
        """Повертає зарплату: базова ставка + загальний досвід * 250."""
        salary = self.base_salary + (self.work_experience * 250)
        self.final_salary = round(salary, 2)
        return self.final_salary

    def get_salary_info(self) -> Dict[str, any]:
        info = super().get_salary_info()
        info["Загальний досвід роботи"] = self.work_experience
        return info

# Клас
class SchoolClass:
    def __init__(self, parallel: int, vertical: str):
        self.parallel = parallel            # Паралель (1, 2, ..., 11)
        self.vertical = vertical            # Вертикаль (А, Б, В, ...)
        self.students: List[Student] = []   # Список об'єктів типу Student

    def add_student(self, student: Student) -> None:
        """Додавання учня до класу"""
        self.students.append(student)

    def promote(self) -> bool:
        """
        Переведення класу.
        True - переведення на наступний рік, False, якщо клас 11.
        """
        if self.parallel == 11:
            return False
        self.parallel += 1
        new_name = self.get_full_name()     # Оновлення назви класу
        for student in self.students:
            student.class_name = new_name   # Оновлення класу, до якого належить учень
        return True

    def student_count(self) -> int:
        """Повертає загальну кількість учнів у класі."""
        return len(self.students)

    def get_full_name(self) -> str:
        """Повертає повну назву класу (Паралель|Вертикаль)."""
        return f"{self.parallel}{self.vertical}"

# Школа
class School:
    def __init__(self):
        self.classes: List[SchoolClass] = []    # Список об'єктів типу SchoolClass

    def add_class(self, school_class: SchoolClass) -> None:
        """Додає об'єкт класу до списку школи."""
        self.classes.append(school_class)

    def total_students(self) -> int:
        """Повертає загальну кількість учнів у школі."""
        return sum(cls.student_count() for cls in self.classes)

    def avg_students(self) -> float:
        """Повертає середню кількість учнів у класах школи."""
        return round(self.total_students() / len(self.classes), 2)

    def max_min_students(self) -> Dict[str, Tuple[int, str]]:
        """Повертає класи з найбільшою та найменшою кількістю учнів."""
        # Створення списку кортежів (Кількість учнів, Назва класу)
        students_in_class = [(cls.student_count(), cls.get_full_name()) for cls in self.classes]

        # Знаходження максимальної та мінімальної кількості учнів у відповідному класі
        max_count, max_class = max(students_in_class, key=lambda x: x[0])  # Порівняння по першому елементу (x[0])
        min_count, min_class = min(students_in_class, key=lambda x: x[0])

        return {
            "max": (max_count, max_class),
            "min": (min_count, min_class)
        }

    def gender_percentage(self) -> dict:
        """Повертає відсоток хлопців та дівчат у школі."""
        male = 0    # Чоловік
        female = 0  # Жінка

        # Перебір учнів у всіх класах
        for cls in self.classes:
            for student in cls.students:
                if student.gender == "male":
                    male += 1
                elif student.gender == "female":
                    female += 1

        total = male + female

        return {
            "male": male / total * 100,
            "female": female / total * 100
        }

    def promote_classes(self) -> None:
        """Переводить всі класи на рік вперед."""
        new_classes = []

        for cls in self.classes:
            if cls.promote():
                new_classes.append(cls)

        # Оновлення списку класів школи
        self.classes = new_classes