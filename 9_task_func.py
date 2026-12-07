from decimal import Decimal


def greet(name):
    print(f"Привет {name}")


greet("Павел")


def format_income(total_cop):
    total_rub = f"{total_cop / 100:.2f}  руб"

    return total_rub


print(format_income(100000))


def cop_to_rub(total_cop):
    rubles = Decimal(total_cop / 100)
    return rubles


def rub_to_cop(rubles):
    total_cop = Decimal(rubles * 100)
    return total_cop


def pay_for_shifts(hours, rate=300):
    if hours > 8:
        overtime = hours - 8
        shifts = 8 * rate + overtime * 2 * rate
        return shifts
    else:
        shifts = hours * rate
        return shifts


print(pay_for_shifts(8, 20))
print(pay_for_shifts(10, 20))


def is_valid_shifts(hours):
    if isinstance(hours, int) and 1 <= hours <= 12:
        return True
    return False


def daily_report(shifts, rate=300):
    total_hours = 0
    total_pay = 0

    for hours in shifts:
        total_hours += hours
        if hours > 8:
            overtime = hours - 8
            total_pay += overtime * 2 * rate + 8 * rate
        else:
            total_pay += hours * rate

    return (f"Смен: {len(shifts)}, "
            f"часов: {total_hours}, "
            f"доход: {total_pay} руб")


print(daily_report([1, 2, 2, 8, 12]))


def parse_hours(text):
    text = text.strip()  # Убираем пробелы по краям
    try:
        return int(text)  # Попробовали -> Получилось -> Вернули int
    except ValueError:  # Не получилось, вернули None
        return None


# Скомплектованный бот

def show_menu():
    print("1. Добавить смену")
    print("2. Показать отчёт за день")
    print("3. Выход")


def add_shifts(shifts):
    text = input("Введите сколько часов в смене? ")
    hours = parse_hours(text)
    if hours is None:
        print("Не понял, введите число ")
        return
    if not (1 <= hours <= 12):
        print("Должно попадать в диапазон 1-12")
        return
    shifts.append(hours)
    print(f"Смена на {hours} часов добавлена.")


def make_report(shifts, rate=300):
    if len(shifts) == 0:
        print("Смен пока нет")
        return
    total_hours = 0
    total_pay = 0
    for hours in shifts:
        total_hours += hours
        if hours > 8:
            overtime = hours - 8
            total_pay += overtime * 2 * rate + 8 * rate
        else:
            total_pay += hours * rate

    return (f"Смен: {len(shifts)}, "
            f"часов: {total_hours}, "
            f"доход: {total_pay} руб")


shifts = []
while True:
    show_menu()
    selection_an_item = input("Выберите пункт")
    if selection_an_item == "1":
        add_shifts(shifts)
    elif selection_an_item == "2":
        print(make_report(shifts))
    elif selection_an_item == "3":
        print("До свидания")
        break
    else:
        print("Такого пункта нет")


