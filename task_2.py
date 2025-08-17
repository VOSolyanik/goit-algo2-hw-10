class Teacher:
    def __init__(
        self,
        first_name: str,
        last_name: str,
        age: int,
        email: str,
        can_teach_subjects: set[str]
    ):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = can_teach_subjects
        self.assigned_subjects: set[str] = set()
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}, {self.age} років"
    
    def __repr__(self):
        return f"Teacher({self.first_name} {self.last_name}, {self.age}, {self.can_teach_subjects})"


def create_schedule(subjects: set[str], teachers: list[Teacher]) -> list[Teacher] | None:
    uncovered_subjects = subjects.copy()
    schedule = []
    available_teachers = [teacher for teacher in teachers]
    
    while uncovered_subjects:
        best_teacher = None
        max_coverage = 0
        
        # Знаходимо викладача з найкращим покриттям
        for teacher in available_teachers:
            # Кількість непокритих предметів, які може викладати цей викладач
            coverage = len(teacher.can_teach_subjects.intersection(uncovered_subjects))
            
            # Вибираємо викладача з найбільшим покриттям
            # Якщо покриття однакове, вибираємо наймолодшого
            if coverage > max_coverage or (coverage == max_coverage and coverage > 0 and 
                                         (best_teacher is None or teacher.age < best_teacher.age)):
                best_teacher = teacher
                max_coverage = coverage
        
        # Якщо не знайдено викладача, який може покрити хоча б один предмет
        if best_teacher is None or max_coverage == 0:
            return None
        
        # Призначаємо викладачу предмети
        subjects_to_assign = best_teacher.can_teach_subjects.intersection(uncovered_subjects)
        best_teacher.assigned_subjects = subjects_to_assign
        
        # Оновлюємо списки
        schedule.append(best_teacher)
        available_teachers.remove(best_teacher)
        uncovered_subjects -= subjects_to_assign
        
    # Якщо всі предмети покриті, повертаємо розклад
    return schedule


def main() -> None:
    # Множина предметів
    subjects = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія', 'Географія'}
    
    # Створення списку викладачів
    teachers = [
        Teacher("Олександр", "Іваненко", 45, "o.ivanenko@example.com", 
                {'Математика', 'Фізика'}),
        Teacher("Марія", "Петренко", 38, "m.petrenko@example.com", 
                {'Хімія'}),
        Teacher("Сергій", "Коваленко", 50, "s.kovalenko@example.com", 
                {'Інформатика', 'Математика'}),
        Teacher("Наталія", "Шевченко", 29, "n.shevchenko@example.com", 
                {'Біологія', 'Хімія'}),
        Teacher("Дмитро", "Бондаренко", 35, "d.bondarenko@example.com", 
                {'Фізика', 'Інформатика'}),
        Teacher("Олена", "Гриценко", 42, "o.grytsenko@example.com", 
                {'Біологія'})
    ]
    # Виклик функції створення розкладу
    schedule = create_schedule(subjects, teachers)
    
    # Виведення розкладу
    if schedule:
        print("СКЛАДЕНИЙ РОЗКЛАД ЗАНЯТЬ:")
        print("="*45)
        
        for i, teacher in enumerate(schedule, 1):
            print(f"{i}. {teacher.first_name} {teacher.last_name}, {teacher.age} років")
            print(f"   Email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(sorted(teacher.assigned_subjects))}")
            print()
        
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
        
        # Аналіз проблеми
        print("\nАНАЛІЗ ПРОБЛЕМИ:")
        all_teachable = set()
        for teacher in teachers:
            all_teachable.update(teacher.can_teach_subjects)
        
        missing_subjects = subjects - all_teachable
        if missing_subjects:
            print(f"Предмети, які ніхто не може викладати: {sorted(missing_subjects)}")
        else:
            print("Теоретично всі предмети можуть бути покриті, але алгоритм не зміг знайти рішення.")


if __name__ == '__main__':
    main()