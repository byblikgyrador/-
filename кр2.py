#1
item1 = input('Первый игрок: ')
item2 = input('Второй игрок: ')
if item1 not in ['к', 'н', 'б'] or item2 not in ['к', 'н', 'б']:
    print('Ошибка! Введите 'к', 'н' или 'б'.')
else:    
    if item1 == 'к' and item2 == 'н':
        print('Первый игрок победил!')
    elif item1 == 'н' and item2 == 'к':
        print('Второй игрок победил!') 
    elif item1 == 'н' and item2 == 'б':
        print('Первый игрок победил!')
    elif item1 == 'б' and item2 == 'н':
        print('Второй игрок победил!')
    elif item1 == 'б' and item2 == 'к':
        print('Первый игрок победил!')
    elif item1 == 'к' and item2 == 'б':
        print('Второй игрок победил!')
    elif item1 == item2:
        print('Ничья!')

#2
a_all=0
b_len=0
while True:
    max_length = ''
    word = input('Введите слово: ')
    word = word.lower().strip()
    if word != 'стоп':
        a_all += 1
        if len(word) > 5:
            b_len += 1
        for i in word:
            if len(i) > len(max_length):
                max_length = i
            elif len(i) == len(max_length):
                max_length = i
        c=len(word)
    else:
        break
print(f'кол-во слов: {a_all}')
print(f'кол-во слов длиннее 5 символов: {b_len}')
print(f'Самое длинное слово: {max_length}')
print(f'Длина самого длинного слова: {c}')

#3
n = int(input('> '))
m=0
for i in range(n):    
    for _ in range(i):        
        print(' ', end='')    
    for _ in range(2 * (n - i) - 1):        
        print('*', end='')        
        m += 1    
    print()
for i in range(n - 2, -1, -1):    
    for _ in range(i):        
        print(' ', end='')    
    for _ in range(2 * (n - i) - 1):        
        print('*', end='')       
        m += 1    
    print()
print(m)

#4
nums = [4, 11, 7, 20, 3, 15, 8]
even = [x for x in nums if x % 2 == 0]
x = [x for x in nums if x % 2 != 0]
k = nums.pop(2)
print(f'{even}\n{x}\n{sum(even)}\n{sum(x)}\n{nums.reverse()}\n{k}\n{nums}\n{nums[1:4]}\n{nums[::2]}')

#5
schedule = [
    ('Пн', 'математика'),
    ('Пн', 'физика'),
    ('Пн', 'история'),
    ('Вт', 'математика'),
    ('Вт', 'информатика'),
    ('Ср', 'физика'),
]
for day, item in schedule:
    print(f'{day}: {item}')
mon = {item for day, item in schedule if day == 'Пн'}
tue = {item for day, item in schedule if day == 'Вт'}
all_subjects = {item for _, item in schedule}
distinct_days = {day for day, _ in schedule}
print(f'''оба дня: {sorted(mon & tue)}\nв понедельник: {sorted(mon - tue)}\nв одном из дней: {sorted(mon | tue)}\n
      все предметы: {sorted(all_subjects)}\nкол-во учебных дней: {len(distinct_days)}''')

#6
def ticket_price(age):
    if age <= 6:
        return 0
    elif age <= 17:
        return 150
    elif age <= 64:
        return 300
    else:
        return 100
def total_price(ages):
    total = 0
    for age in ages:
        total += ticket_price(age)
    return total

n = int(input('кол-во зрителей: '))
age = []
for i in range(n):
    age = int(input(f'возраст зрителя {i + 1}: '))
    age.append(age)
free_tickets = 0
for age in age:
    if ticket_price(age) == 0:
        free_tickets += 1
print(f'общая стоимость: {total_price(age)}\nкол-во бесплатных билетов: {free_tickets}')

#7
students = [
    ("Анна", [5, 4, 5, 5]),
    ("Борис", [3, 4, 3]),
    ("Вера", [2, 3, 2, 3, 2]),
    ("Гена", []),
    ("Дима", [4, 4, 5, 4]),
    ("Елена", [5, 5, 5]),
]
def average(grades):
    if not grades:
        return 0
    return sum(grades) / len(grades)
def status(avg):
    if avg == 0:
        return "нет оценок"
    elif avg >= 4.5:
        return "отличник"
    elif avg >= 3.5:
        return "хорошист"
    elif avg >= 2.5:
        return "троечник"
    else:
        return "неуспевающий"

print(f"{'Имя':<10} {'Оценок':<8} {'Среднее':<9} {'Статус':<15}")
for name, grades in students:
    avg = average(grades)
    st = status(avg)
    print(f"{name:<10} {len(grades):<8} {avg:<9.2f} {st:<15}")
excellent = []
no_grades = []
for name, grades in students:
    st = status(average(grades))
    if st == "отличник":
        excellent.append(name)
    elif st == "нет оценок":
        no_grades.append(name)
print(f"отличники: {', '.join(excellent)}")
print(f"без оценок: {', '.join(no_grades)}")
all_grades = set()
for name, grades in students:
    for grade in grades:
        all_grades.add(grade)
print(f"оценки: {sorted(all_grades)}")
def best_student(students_list):
    best_name = ""
    best_avg = -1
    for name, grades in students_list:
        avg = average(grades)
        if avg > best_avg:
            best_avg = avg
            best_name = name
    return best_name, best_avg

top_name, top_avg = best_student(students)
print(f"лучший: {top_name} ({top_avg:.2f})")