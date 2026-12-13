rates = {
    "пн": 300,
    "вт": 320,
    "ср": 310,
    "чт": 330,
    "пт": 350,
    "сб": 400,
    "вс": 500
}

shifts = {}


def show_menu():
    print("1. Добавь смену")
    print("2. Показать счёт за смену")
    print("3. Выход")


def parse_hours(text):
    text = text.strip()
    try:
        return int(text)
    except ValueError:
        return None


def add_shifts(shifts):
    valid_days = ["пн", "вт", "ср", "чт", "пт", "сб", "вс"]
    suggestions = []
    day = input("Введите день ")
    text = input("Введите сколько часов в смене ")
    day = day.strip().lower()
    for correct_day in valid_days:
        if day.startswith(correct_day[:2]):   # если первые 2 буквы совпадают
            suggestions.append(correct_day)
    if len(suggestions) == 1:
        print(f"Похоже, ты имел в виду '{suggestions[0]}'. Подтвердить? (да/нет)")
        confirm = input().strip().lower()
        if confirm == "да":
            day = suggestions[0]
        else:
            return  # отменяем код
    elif len(suggestions) > 1:
        print(f"Не понял день. Возможные варианты: {', '.join(suggestions)}. Попробуй ещё раз.")
        return  # Если совпадений 0 — ничего не делаем, дальше сработает проверка if day not in rates
    hours = parse_hours(text)
    if hours is None:
        print("Не понял введите число")
        return
    if not (1 <= hours <= 12):
        print("Должно быть в диапазоне 1-12")
        return
    if day not in rates:
        print("Такого дня не знаю")
        return
    if day in shifts:
        print(f"на {day} уже есть смена ({shifts[day]}ч). Ты точно хочешь изменить (да/нет)")
        confirm = input().strip().lower()
        if confirm != "да":
            print("Смена не изменена")
            return
    shifts[day] = hours
    print(f"Смена на {hours} часов добавлена ({day})")


def make_report(shifts, rates):
    if len(shifts) == 0:
        return "Смен пока нет"
    total_hours = 0
    dear_shifts = []  # дорогие смены
    long_shifts = []  # длинные смены более 8 ч
    total_pay = 0
    for day, hours in shifts.items():
        total_hours += hours
        if hours > 8:
            long_shifts.append(day)  # добавляем длинные смены
            overtime = hours - 8
            total_pay += overtime * 2 * rates[day] + 8 * rates[day]
        else:
            total_pay += hours * rates[day]
    for day, rate in rates.items():
        if rate > 330:
            dear_shifts.append(day)
    return (f"Всего отработано часов: {total_hours}\n"
            f"Денег заработано: {total_pay} рублей\n"
            f"Длинные смены (больше 8 ч): {', '.join(long_shifts) if long_shifts else 'нет'}\n"
            f"Дни со ставкой выше 330 руб/час: {', '.join(dear_shifts)}")


while True:
    show_menu()
    selection_an_item = input("Введите пункт ")
    if selection_an_item == "1":
        add_shifts(shifts)
    elif selection_an_item == "2":
        print(make_report(shifts, rates))
    elif selection_an_item == "3":
        print("До свидания")
        break
    else:
        print("Такого пункта нет")