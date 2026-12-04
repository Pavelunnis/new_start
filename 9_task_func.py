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


def pay_for_shifts(hours, rate):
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


salary_in_hour = 300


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
