class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []      # Список пройденных курсов
        self.courses_in_progress = []   # Список текущих курсов
        self.grades = {}                # Формат: {'Python': [8, 9], 'Git': [10]}

    def rate_lecture(self, lecturer, course, grade):
        # Проверяем, что передан именно объект класса Lecturer
        if isinstance(lecturer, Lecturer) and course in self.courses_in_progress and course in lecturer.courses_attached:
            if 1 <= grade <= 10:
                # Если курс уже есть в словаре оценок лектора, добавляем новую оценку в список
                if course in lecturer.grades:
                    lecturer.grades[course] += [grade]
                else:
                    # Иначе создаём новую запись: курс: список с первой оценкой
                    lecturer.grades[course] = [grade]
            else:
                return 'Ошибка: оценка должна быть от 1 до 10'
        else:
            return 'Ошибка'

    def _get_average_grade(self):
        if not self.grades:
            return 0.0
        # Собираем все оценки из вложенных списков словаря в один список
        all_grades = [g for grades_list in self.grades.values() for g in grades_list]
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        avg = self._get_average_grade()
        # Объединяем списки курсов в строку через запятую или ставим заглушку
        in_prog = ', '.join(self.courses_in_progress) if self.courses_in_progress else 'Не указаны'
        finished = ', '.join(self.finished_courses) if self.finished_courses else 'Не указаны'
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg:.1f}\n"
                f"Курсы в процессе изучения: {in_prog}\n"
                f"Завершенные курсы: {finished}")

    # Перегрузка операторов сравнения
    # Сравниваем только объекты одного типа (Student с Student)
    def __gt__(self, other):
        if isinstance(other, Student):
            return self._get_average_grade() > other._get_average_grade()

    def __lt__(self, other):
        if isinstance(other, Student):
            return self._get_average_grade() < other._get_average_grade()

    def __eq__(self, other):
        if isinstance(other, Student):
            return self._get_average_grade() == other._get_average_grade()

    def __ne__(self, other):
        res = self.__eq__(other)
        return not res if res is not NotImplemented else NotImplemented

    def __le__(self, other):
        return self.__lt__(other) or self.__eq__(other)

    def __ge__(self, other):
        return self.__gt__(other) or self.__eq__(other)


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []  # Курсы, за которые отвечает преподаватель


class Lecturer(Mentor): # Наследуется от Mentor. Добавляет собственный словарь оценок от студентов.
    def __init__(self, name, surname):
        super().__init__(name, surname)  # Вызываем конструктор родителя для инициализации базовых методов
        self.grades = {}                 # Уникальный атрибут: {'Python': [9, 8]}

    def _get_average_grade(self):
        if not self.grades:
            return 0.0
        all_grades = [g for grades_list in self.grades.values() for g in grades_list]
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        avg = self._get_average_grade()
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {avg:.1f}")

    # Операторы сравнения для лекторов (аналогично Student)
    def __gt__(self, other):
        if isinstance(other, Lecturer):
            return self._get_average_grade() > other._get_average_grade()
        return NotImplemented
    def __lt__(self, other):
        if isinstance(other, Lecturer):
            return self._get_average_grade() < other._get_average_grade()
        return NotImplemented
    def __eq__(self, other):
        if isinstance(other, Lecturer):
            return self._get_average_grade() == other._get_average_grade()
        return NotImplemented
    def __ne__(self, other):
        res = self.__eq__(other)
        return not res if res is not NotImplemented else NotImplemented
    def __le__(self, other):
        return self.__lt__(other) or self.__eq__(other)
    def __ge__(self, other):
        return self.__gt__(other) or self.__eq__(other)


class Reviewer(Mentor): # Наследуется от Mentor. Реализует метод выставления оценок студентам.
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}")


# ================= ГЛОБАЛЬНЫЕ ФУНКЦИИ =================

def average_student_hw_grade(students_list, course_name):
    """
    Вычисляет среднюю оценку за домашние задания по всем студентам из списка
    строго в рамках указанного курса.
    """
    total = []
    for student in students_list:
        # Проверяем, есть ли у студента оценки именно за этот курс
        if course_name in student.grades:
            total.extend(student.grades[course_name])  # Добавляем список оценок в общий пул
    if not total:
        return 0.0
    return sum(total) / len(total)


def average_lecturer_grade(lecturers_list, course_name):
    """
    Аналогичная функция, но считает средний балл лекторов за конкретный курс.
    """
    total = []
    for lecturer in lecturers_list:
        if course_name in lecturer.grades:
            total.extend(lecturer.grades[course_name])
    if not total:
        return 0.0
    return sum(total) / len(total)


# ================= ТЕСТИРОВАНИЕ =================
# 1. Проверка через isinstance()
lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
print(isinstance(lecturer, Mentor))
print(isinstance(reviewer, Mentor)) 
print(lecturer.courses_attached)    
print(reviewer.courses_attached)    

# 2. Создаём по 2 экземпляра каждого класса (демонстрация независимости объектов)
rev1 = Reviewer('Елена', 'Максимова')
rev2 = Reviewer('Тимур', 'Анвартдинов')

lect1 = Lecturer('Олег', 'Булыгин')
lect2 = Lecturer('Александр', 'Мужев')

stud1 = Student('Константин', 'Березин', 'М')
stud2 = Student('Саша', 'Грей', 'Ж')

# 3. Назначаемм курсы
stud1.courses_in_progress = ['Python', 'Git']
stud1.finished_courses = ['Введение в программирование']
stud2.courses_in_progress = ['Python', 'Java']
stud2.finished_courses = ['Английский для IT']

lect1.courses_attached = ['Python']
lect2.courses_attached = ['Python', 'Git']

rev1.courses_attached = ['Python', 'Git']
rev2.courses_attached = ['Python', 'Java']

# 4. Вызываем rate_hw (ревьюеры оценивают стуждентов)
rev1.rate_hw(stud1, 'Python', 8)
rev1.rate_hw(stud1, 'Git', 9)
rev2.rate_hw(stud2, 'Python', 10)
rev2.rate_hw(stud2, 'Python', 9)
rev2.rate_hw(stud2, 'Java', 8)

# 5. Вызываем rate_lecture (студенты оценивают лекторов)
stud1.rate_lecture(lect1, 'Python', 7)
stud1.rate_lecture(lect2, 'Python', 8)
stud1.rate_lecture(lect2, 'Git', 10)
stud2.rate_lecture(lect1, 'Python', 9)
stud2.rate_lecture(lect2, 'Python', 7)

# 6. Выводим информацию через перегруженный __str__
print("--- РЕВЬЮЕРЫ ---")
print(rev1)
print(rev2)
print("\n--- ЛЕКТОРЫ ---")
print(lect1)
print(lect2)
print("\n--- СТУДЕНТЫ ---")
print(stud1)
print(stud2)

# 7. Сравниваем объекты через перегруженные операторы
print("\n--- СРАВНЕНИЕ ---")
print(f"stud1 > stud2: {stud1 > stud2}")
print(f"lect1 < lect2: {lect1 < lect2}")
print(f"stud1 == stud1: {stud1 == stud1}")

# 8. Вызываем глобальные функции подсчёта средних оценок по конкретному курсу
print("\n--- ГЛОБАЛЬНЫЕ ФУНКЦИИ ---")
print(f"Средняя оценка за ДЗ по курсу Python: {average_student_hw_grade([stud1, stud2], 'Python'):.2f}")
print(f"Средняя оценка за лекции по курсу Python: {average_lecturer_grade([lect1, lect2], 'Python'):.2f}")
print(f"Средняя оценка за лекции по курсу Git: {average_lecturer_grade([lect1, lect2], 'Git'):.2f}")

