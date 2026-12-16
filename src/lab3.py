# Лабораторна робота №3. Операції зі структурами даних
# Варіант: 13. Аналіз медичних даних
# ПІБ: Юзков Дмитро Олександрович, група КН-25-2

from collections import Counter, defaultdict
from functools import reduce


def make(name, age, diagnosis, treatment, days, cost):
    return {"name": name, "age": age, "diagnosis": diagnosis,
            "treatment": treatment, "days": days, "cost": cost}


# Набір даних
patients = [
    make("Коваленко Іван", 45, "Гіпертонія", "Медикаменти", 7, 4200),
    make("Мельник Олена", 32, "Грип", "Медикаменти", 5, 1800),
    make("Шевченко Петро", 61, "Діабет", "Дієта", 10, 6500),
    make("Бондар Марія", 27, "Перелом", "Операція", 14, 18500),
    make("Ткаченко Олег", 53, "Гіпертонія", "Фізіотерапія", 9, 5300),
    make("Кравченко Анна", 19, "Грип", "Медикаменти", 4, 1500),
    make("Олійник Сергій", 70, "Пневмонія", "Медикаменти", 16, 12400),
    make("Поліщук Ірина", 38, "Мігрень", "Медикаменти", 3, 2100),
    make("Лисенко Андрій", 49, "Діабет", "Медикаменти", 8, 7200),
    make("Савченко Юлія", 24, "Перелом", "Фізіотерапія", 11, 6900),
    make("Руденко Максим", 58, "Пневмонія", "Фізіотерапія", 13, 9800),
    make("Мороз Катерина", 42, "Мігрень", "Дієта", 2, 1200),
]


# Додавання, видалення, оновлення
def add_patient(data, patient):
    """Додає пацієнта в список."""
    data.append(patient)


def remove_patient(data, index):
    """Видаляє пацієнта за індексом і повертає його."""
    return data.pop(index)


def update_patient(data, index, changes):
    """Оновлює дані пацієнта через об'єднання словників."""
    data[index] = data[index] | changes


# Пошук і фільтрація
def find_patients(data, text):
    """Шукає пацієнтів за частиною прізвища, імені або діагнозу."""
    text = text.lower()
    return list(filter(lambda p: text in p["name"].lower() or text in p["diagnosis"].lower(), data))


def filter_by_age(data, min_age, max_age):
    """Повертає пацієнтів у заданому віковому діапазоні."""
    return list(filter(lambda p: min_age <= p["age"] <= max_age, data))


# Статистика
def get_stats(data, key):
    """Рахує мінімум, максимум і середнє за числовим полем."""
    values = list(map(lambda p: p[key], data))
    return min(values), max(values), sum(values) / len(values)


def total_cost(data):
    """Рахує загальну вартість лікування."""
    return reduce(lambda acc, p: acc + p["cost"], data, 0)


# Групування та агрегація
def group_by_diagnosis(data):
    """Групує пацієнтів за діагнозом."""
    groups = defaultdict(list)
    for p in data:
        groups[p["diagnosis"]].append(p)
    return dict(groups)


def count_treatments(data):
    """Рахує, скільки разів зустрічається кожен вид лікування."""
    return Counter(p["treatment"] for p in data)


# Сортування та зрізи
def most_expensive(data, n):
    """Повертає n пацієнтів з найдорожчим лікуванням."""
    return sorted(data, key=lambda p: p["cost"], reverse=True)[:n]


# Множини
def compare_treatments(data, first, second):
    """Порівнює множини видів лікування для двох діагнозів."""
    a = {p["treatment"] for p in data if p["diagnosis"].lower() == first.lower()}
    b = {p["treatment"] for p in data if p["diagnosis"].lower() == second.lower()}
    return a | b, a & b, a - b


# Виведення та перевірка вводу
def show(data):
    if not data:
        print("Записів не знайдено.")
        return
    print(f"{'№':<3}{'Пацієнт':<17}{'Вік':<5}{'Діагноз':<12}{'Лікування':<14}{'Днів':<6}{'Вартість':>8}")
    print("-" * 65)
    for i, p in enumerate(data, 1):
        print(f"{i:<3}{p['name']:<17}{p['age']:<5}{p['diagnosis']:<12}{p['treatment']:<14}{p['days']:<6}{p['cost']:>8}")


def read_int(prompt, minimum, maximum):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Помилка: введіть ціле число.")
            continue
        if minimum <= value <= maximum:
            return value
        print(f"Помилка: введіть число від {minimum} до {maximum}.")


def read_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Помилка: поле не може бути порожнім.")


# Пункти меню
def menu_show():
    show(patients)


def menu_add():
    add_patient(patients, make(
        read_text("Прізвище та ім'я: "), read_int("Вік: ", 0, 120),
        read_text("Діагноз: "), read_text("Лікування: "),
        read_int("Днів лікування: ", 1, 3650), read_int("Вартість, грн: ", 0, 10_000_000)))
    print("Пацієнта додано.")


def menu_remove():
    if not patients:
        print("Список порожній.")
        return
    show(patients)
    index = read_int("Номер пацієнта: ", 1, len(patients)) - 1
    print(f"Видалено: {remove_patient(patients, index)['name']}")


def menu_update():
    if not patients:
        print("Список порожній.")
        return
    show(patients)
    index = read_int("Номер пацієнта: ", 1, len(patients)) - 1
    update_patient(patients, index, {
        "diagnosis": read_text("Новий діагноз: "),
        "treatment": read_text("Нове лікування: ")})
    print("Дані оновлено.")


def menu_find():
    show(find_patients(patients, read_text("Прізвище або діагноз: ")))


def menu_age():
    low = read_int("Вік від: ", 0, 120)
    show(filter_by_age(patients, low, read_int("Вік до: ", low, 120)))


def menu_stats():
    if not patients:
        print("Список порожній.")
        return
    for key, title in [("age", "Вік"), ("days", "Днів лікування"), ("cost", "Вартість, грн")]:
        low, high, avg = get_stats(patients, key)
        print(f"{title}: мін. {low}, макс. {high}, середнє {avg:.1f}")
    print(f"Загальна вартість лікування: {total_cost(patients)} грн")


def menu_groups():
    for diagnosis, group in group_by_diagnosis(patients).items():
        names = ", ".join(p["name"] for p in group)
        print(f"{diagnosis} ({len(group)}): {names}")
    print("\nВиди лікування:")
    for treatment, count in count_treatments(patients).most_common():
        print(f"  {treatment}: {count}")


def menu_top():
    if not patients:
        print("Список порожній.")
        return
    show(most_expensive(patients, read_int("Скільки записів показати: ", 1, len(patients))))


def menu_sets():
    first, second = read_text("Перший діагноз: "), read_text("Другий діагноз: ")
    union, common, diff = compare_treatments(patients, first, second)
    for title, items in [("Об'єднання", union), ("Перетин", common), ("Різниця", diff)]:
        print(f"{title}: {', '.join(sorted(items)) or 'порожньо'}")


# Головне меню
def main():
    menu = {
        1: ("Показати всіх пацієнтів", menu_show),
        2: ("Додати пацієнта", menu_add),
        3: ("Видалити пацієнта", menu_remove),
        4: ("Оновити дані пацієнта", menu_update),
        5: ("Пошук за прізвищем або діагнозом", menu_find),
        6: ("Фільтр за віком", menu_age),
        7: ("Статистика", menu_stats),
        8: ("Групування за діагнозом", menu_groups),
        9: ("Найдорожче лікування", menu_top),
        10: ("Порівняти лікування двох діагнозів", menu_sets),
    }
    try:
        while True:
            print("\n==== Аналіз медичних даних ====")
            for number, (title, _) in menu.items():
                print(f"{number}. {title}")
            print("0. Вихід")
            choice = read_int("Оберіть опцію: ", 0, len(menu))
            if choice == 0:
                break
            menu[choice][1]()
    except (KeyboardInterrupt, EOFError):
        print()
    print("Дякуємо за використання програми!")


if __name__ == "__main__":
    main()
