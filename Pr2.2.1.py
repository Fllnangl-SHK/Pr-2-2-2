# Данные группы
students = [
    "Шейко",
    "Горб",
    "Есин",
    "Ляпин",
    "Купецков",
    "Куклева"
]

subjects = [
    "Математика", "Физика", "Информатика", "История"
]

# Оценки: словарь {студент: {предмет: оценка}}
grades = {
    "Шейко":    {"Математика": 5, "Физика": 4, "Информатика": 5, "История": 3},
    "Горб":    {"Математика": 4, "Физика": 4, "Информатика": 4, "История": 4},
    "Есин":   {"Математика": 3, "Физика": 2, "Информатика": 3, "История": 2},
    "Ляпин":    {"Математика": 5, "Физика": 5, "Информатика": 5, "История": 5},
    "Купецков":  {"Математика": 2, "Физика": 3, "Информатика": 2, "История": 3},
    "Куклева":  {"Математика": 4, "Физика": 5, "Информатика": 5, "История": 4}
}
#сред арифм
def average(lst):
    return sum(lst) / len(lst)
#средний балл и списк имён
def main():
    print("=" * 50)
    print("1. Категории студенточек по среднему баллу:")
    supermolodci = []   # >= 4.5
    molodci = []   # 3.5 ... 4.5
    ostalnye = []     # < 3.5 (жертвы для буллинга)

    for s in students:
        avg = average(list(grades[s].values()))
        if avg >= 4.5:
            supermolodci.append(s)
        elif avg >= 3.5:
            molodci.append(s)
        else:
            ostalnye.append(s)

    print(f"   Отличники (средний >= 4.5): {', '.join(supermolodci) if supermolodci else 'нет'}")
    print(f"   Хорошисты (3.5 <= средний < 4.5): {', '.join(molodci) if molodci else 'нет'}")
    print(f"   Остальные (средний < 3.5): {', '.join(ostalnye) if ostalnye else 'нет'}")

#сколько раз встречается оценок
    print("\n" + "=" * 50)
    print("2. Количество каждой оценки по всему журналу:")
    counts = {2:0, 3:0, 4:0, 5:0}
    for s in students:
        for mark in grades[s].values():
            counts[mark] += 1
    for mark in (2,3,4,5):
        print(f"   Оценка {mark}: {counts[mark]} раз(а)")

#каждый предмет с пятёрочкой
    print("\n" + "=" * 50)
    print("3. Студенты, получившие 5 по каждому предмету:")
    for subj in subjects:
        fives = [s for s in students if grades[s][subj] == 5]
        print(f"   {subj}: {', '.join(fives) if fives else 'нет таких студентов'}")

#без двоечек
    print("\n" + "=" * 50)
    print("4. Предметы без двоек:")
    good_subjects = []
    for subj in subjects:
        if all(grades[s][subj] != 2 for s in students):
            good_subjects.append(subj)
    print(f"   {', '.join(good_subjects) if good_subjects else 'все предметы имеют двойки'}")

#предмет с максимум двоечек
    print("\n" + "=" * 50)
    print("5. Предмет(ы) с максимальным количеством двоек:")
    max_twos = -1
    worst_subjects = []
    for subj in subjects:
        twos = sum(1 for s in students if grades[s][subj] == 2)
        if twos > max_twos:
            max_twos = twos
            worst_subjects = [subj]
        elif twos == max_twos:
            worst_subjects.append(subj)
    print(f"   Предмет(ы): {', '.join(worst_subjects)}  (двоек: {max_twos})")

#подсосы (студенты с макс пят)
    print("\n" + "=" * 50)
    print("6. Студент(ы) с максимальным количеством пятёрок:")
    max_fives = -1
    best_students = []
    for s in students:
        fives = sum(1 for m in grades[s].values() if m == 5)
        if fives > max_fives:
            max_fives = fives
            best_students = [s]
        elif fives == max_fives:
            best_students.append(s)
    print(f"   Студент(ы): {', '.join(best_students)}  (пятёрок: {max_fives})")

#Для каждого студента предметы с оценкой ниже 4
    print("\n" + "=" * 50)
    print("7. Предметы с оценкой ниже 4 для каждого студента:")
    for s in students:
        low_subjects = [subj for subj in subjects if grades[s][subj] < 4]
        if low_subjects:
            print(f"   {s}: {len(low_subjects)} предмет(ов) – {', '.join(low_subjects)}")
        else:
            print(f"   {s}: нет предметов с оценкой ниже 4")

#студент/предмет с 5
    print("\n" + "=" * 50)
    print("8. Все пары «студент — предмет» с пятёркой:")
    pairs = []
    for s in students:
        for subj in subjects:
            if grades[s][subj] == 5:
                pairs.append(f"{s} — {subj}")
    if pairs:
        for p in pairs:
            print(f"   {p}")
    else:
        print("   Таких пар нет")

# кол-во студ в каждой кат da

    print("\n" + "=" * 50)
    print("9. Количество студентов по категориям:")
    print(f"   Отличники: {len(supermolodci)}")
    print(f"   Хорошисты: {len(molodci)}")
    print(f"   Остальные: {len(ostalnye)}")

if __name__ == "__main__":
    main()