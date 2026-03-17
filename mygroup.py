groupmates = [
    {
        "name": "Анна",
        "surname": "Меньшикова",
        "exams": ["МАТЕМАТИКАаа", "Философия", "Сетевые технологии"],
        "marks": [4, 3, 5]
    },
    {
        "name": "Глеб",
        "surname": "Галыбин",
        "exams": ["История", "Математика", "КТП"],
        "marks": [3, 3, 3]
    },
    {
        "name": "Эвелина",
        "surname": "Караваева",
        "exams": ["Философия", "ИТ", "КТП"],
        "marks": [3, 5, 3]
    }
]

def get_average_mark(marks):
    return sum(marks) / len(marks)

def print_students(students):
    print(u"Имя".ljust(15), u"Фамилия".ljust(15), u"Экзамены".ljust(30), u"Оценки".ljust(20))
    print("-" * 80)
    
    for student in students:
        print(
            student["name"].ljust(15), 
            student["surname"].ljust(15), 
            str(student["exams"]).ljust(30), 
            str(student["marks"]).ljust(20)
        )

def filter_by_average(students, min_average):
    filtered = []
    for student in students:
        avg = get_average_mark(student["marks"])
        if avg > min_average:
            filtered.append(student)
    return filtered

print("Список всех студентов:")
print_students(groupmates)
print("\n" + "="*80 + "\n")

min_avg = float(input("Введите минимальный средний балл для фильтрации: "))

result = filter_by_average(groupmates, min_avg)
print(f"\nСтуденты со средним баллом выше {min_avg}:")
print_students(result)