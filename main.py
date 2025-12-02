import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
from typing import List
from models import School, Worker, Director, Teacher, Guard
from data import load_data

# Константи
STUDENTS_CSV = "students.csv"
SALARIES_CSV = "salaries.csv"

BASE_SALARY_DIRECTOR = 15000
BASE_SALARY_TEACHER = 12000
BASE_SALARY_GUARD = 11000

# ---Сценарій 1---
def get_students_df(school: School) -> pd.DataFrame:
    """Створює та повертає таблицю для побудови графіків."""
    data = [] # Список рядків таблиці

    for cls in school.classes:
        for student in cls.students:
            data.append({
                "parallel": cls.parallel,
                "vertical": cls.vertical,
                "birth_year": student.birth_year,
                "avg_grade": student.avg_grade,
                "class_name": cls.get_full_name(),
                "gender": student.gender
            })

    # Перетворення рядків у таблицю DataFrame
    return pd.DataFrame(data)

def display_school_stats(school: School, title: str) -> None:
    """Виводить статистику школи."""

    # Виконання функції зупиняється якщо учнів немає
    if school.total_students() == 0:
        st.warning("Немає учнів.")
        return

    # Отримання даних
    total_students = school.total_students()
    gender_percentage = school.gender_percentage()
    avg_students = school.avg_students()
    max_min_students = school.max_min_students()

    st.subheader(title)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Загальна кількість учнів у школі:", total_students)
    col2.metric("Відсоток хлопців:", f"{gender_percentage.get('male'):.1f}%")
    col2.metric("Відсоток дівчат:", f"{gender_percentage.get('female'):.1f}%")
    col3.metric("Середня кількість учнів у класах:", f"{avg_students:.0f}")
    col4.metric("Максимальна кількість учнів:", f"{max_min_students['max'][0]} ({max_min_students['max'][1]})")
    col4.metric("Мінімальна кількість учнів:", f"{max_min_students['min'][0]} ({max_min_students['min'][1]})")

def create_graphs(df: pd.DataFrame) -> None:
    """Створює та відображає графіки."""
    if df.empty:
        st.warning("Недостатньо даних для побудови графіків.")
        return

    st.subheader("Графіки")
    # Створення графіків
    fig, ax = plt.subplots(2, 2, figsize=(16, 12))

    # Розподіл кількості учнів по паралелях
    # Групування учнів за паралеллю, підрахунок кількості у кожній групі, перетворення результату у нову таблицю
    parallel_count = df.groupby("parallel").size().reset_index(name="Count")

    ax[0, 0].bar(parallel_count["parallel"], parallel_count["Count"], color="blue")
    ax[0, 0].set_title("Розподіл кількості учнів по паралелях")
    ax[0, 0].set_xlabel("Паралель")
    ax[0, 0].set_ylabel("Кількість учнів")
    ax[0, 0].set_xticks(parallel_count["parallel"])

    # Розподіл середньої кількості учнів по вертикалях
    # Групування класів з паралеллю та вертикаллю, підрахунок учнів у кожному класі, перетворення результату у нову таблицю
    class_sizes = df.groupby(["parallel", "vertical"]).size().reset_index(name="Class_size")
    vertical_avg = class_sizes.groupby("vertical")["Class_size"].mean() # Середнє арифметичне всіх класів

    ax[0, 1].bar(vertical_avg.index, vertical_avg.values, color="orange")
    ax[0, 1].set_title("Розподіл середньої кількості учнів по вертикалях")
    ax[0, 1].set_xlabel("Вертикаль")
    ax[0, 1].set_ylabel('Середня кількість учнів')

    # Лінійний графік кількості учнів від року народження
    # Групування учнів за роком народження, підрахунок їхньої кількості
    birth_year_counts = df.groupby("birth_year").size()

    ax[1, 0].plot(birth_year_counts.index, birth_year_counts.values, marker='o', color='green')
    ax[1, 0].set_title("Кількість учнів від року народження")
    ax[1, 0].set_xlabel("Рік народження")
    ax[1, 0].set_ylabel("Кількість учнів")

    # Графік залежності scatter середньої оцінки учнів від класу
    # Створення графіку scatter, де кожна точка є учнем
    ax[1, 1].scatter(df["class_name"], df["avg_grade"], alpha=0.6, s=50, c=np.where(df["gender"] == "male", "blue", "red"))

    # Середня оцінка класу
    # Групування учнів за назвою класу та обчислення середнього значення колонки avg_grade
    class_avg_grade = df.groupby("class_name")["avg_grade"].mean().reset_index(name="Avg_Class_Grade")
    ax[1, 1].plot(class_avg_grade["class_name"], class_avg_grade["Avg_Class_Grade"], color="black",linestyle="--", label="Середня оцінка класу")

    ax[1, 1].set_title("Середня оцінка учнів від класу")
    ax[1, 1].set_xlabel("Клас")
    ax[1, 1].set_ylabel("Середня оцінка учня")
    ax[1, 1].tick_params(axis="x", labelsize=8)
    ax[1, 1].legend()

    plt.tight_layout()
    st.pyplot(fig)

# ---Сценарій 2---
def add_employees() -> List[Worker]:
    """Повертає список об'єктів працівників школи."""
    employees = [
        Director(name="Віктор", last_name="Коваль", patronymic="Петрович",birth_year=1977, gender="male",
                base_salary=BASE_SALARY_DIRECTOR, teaching_experience=8, management_experience=3),
        Teacher(name="Володимир", last_name="Сорока", patronymic="Володимирович", birth_year=1991, gender="male",
                base_salary=BASE_SALARY_TEACHER, teaching_experience=5),
        Teacher(name="Надія", last_name="Іщенко", patronymic="Миколаївна", birth_year=1986, gender="female",
                base_salary=BASE_SALARY_TEACHER, teaching_experience=7),
        Guard(name="Аркадій", last_name="Мельник", patronymic="Леонідович", birth_year=1975, gender="male",
                base_salary=BASE_SALARY_GUARD, work_experience=14)
    ]
    return employees

def calculate_salaries() -> None:
    """Розраховує зарплати та зберігає їхню таблицю."""
    employees = add_employees()
    salaries = []

    # Розрахунок зарплати
    for employee in employees:
        employee.calculate_salary()
        salaries.append(employee.get_salary_info())

    # Збереження таблиці зарплат у файл CSV
    df_salaries = pd.DataFrame(salaries)

    # Порядок колонок
    columns = ["ПІБ", "Посада", "Базова ставка", "Зарплата", "Педагогічний стаж", "Стаж керування", "Загальний досвід роботи"]

    # Фільтрує дійсні колонки у вказаному порядку
    filtered_columns = [column for column in columns if column in df_salaries.columns]

    df_salaries = df_salaries[filtered_columns]
    df_salaries.to_csv(SALARIES_CSV, index=False, encoding="utf-8")

    # Відображення даних
    st.dataframe(df_salaries[filtered_columns])

# ---Запуск програми---
def main() -> None:
    """Ініціалізація. Запуск сценарію 1 та 2."""
    st.set_page_config(layout="wide")
    st.title("Система керування школою")

    # Збереження стану програми Session State
    if "school" not in st.session_state:
        st.session_state.school = School()
    if "loaded" not in st.session_state:
        st.session_state.loaded = False

    # Інформація про школу
    st.header("Ініціалізація даних з виведенням статичної інформації про класи школи")

    # Якщо натиснуто кнопку або дані завантажені
    if st.button("Завантажити дані учнів") or st.session_state.loaded:
        if not st.session_state.loaded:
            # Завантаження та збереження об'єкта School в Session State
            st.session_state.school = load_data(STUDENTS_CSV)
            st.session_state.loaded = True

        # Виведення інформації
        school = st.session_state.school
        display_school_stats(school, "Інформація про класи школи")

        # Створення графіка
        df_students = get_students_df(school)
        create_graphs(df_students)

        st.markdown("---")

        # Переведення класів на рік вперед
        st.subheader("Переведення класів")

        if st.button("Перевести класи на рік вперед"):
            start_count = school.total_students()
            school.promote_classes()
            final_count = school.total_students()

            st.info(f"Здійснено переведення. Кількість випускників: {start_count - final_count}.")

            # Виведення оновленої статистики
            display_school_stats(school, "Оновлена статистика")

    st.markdown("---")

    # Розрахунок зарплати працівників школи
    st.header("Керування бонусами до зарплати школи")

    if st.button("Розрахувати зарплати та створити файл CSV"):
        calculate_salaries()

# Функція main() викликається тільки з терміналу
if __name__ == "__main__":
    main()