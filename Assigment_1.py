def parse_hours(text):
    text = text.strip()
    try:
        return int(text)
    except ValueError:
        return None


def save_report(text, filename="report.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(text)


# "w" - одна неделя перезаписывается

def show_menu():
    print("1. Добавь смену")
    print("2. Показать счёт за смену")
    print("3. Выход")


shifts = {}


def add_shifts(shifts):
    day = input("Введите день ")
    text = input("Введите сколько часов в смене ")
    day = day.strip().lower()
    hours = parse_hours(text)
    if hours is None:
        print("Не понял, введите число")
        return
    if not (1 <= hours <= 12):
        print("Должно быть в диапазоне 1-12")
        return
    if day in shifts:
        print(f"на {day} уже есть смена ({shifts[day]} ч. Ты точно хочешь её изменить (да/нет)")
        confirm = input().strip().lower()
        if confirm != "да":
            print("Смена не изменена")
            return
    shifts[day] = hours
    print(f"Смена на {hours} часов добавлена ({day})")


def make_report(shifts, rate=300):
    if len(shifts) == 0:
        return "Смен пока нет"
    total_hours = 0
    total_days = len(shifts)
    total_pay = 0
    for day, hours in shifts.items():
        total_hours += hours
        if hours > 8:
            overtime = hours - 8
            total_pay += overtime * 2 * rate + 8 * rate
        else:
            total_pay += hours * rate

    result_dhp = (f"Смен: {total_days} дней "
                  f"часов: {total_hours} часов, "
                  f"доход: {total_pay} рублей")
    save_report(result_dhp)
    return result_dhp


print("Привет! Это доход смен. Давай посчитаем твой доход ")
while True:
    show_menu()
    selection_an_item = input("Введите пункт ")
    if selection_an_item == "1":
        add_shifts(shifts)
    elif selection_an_item == "2":
        print(make_report(shifts))
    elif selection_an_item == "3":
        print("До свидания")
        break
    else:
        print("Такого пункта нет")
