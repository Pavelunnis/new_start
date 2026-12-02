n = 1
while n**2 < 1000:
    n += 1

print("Число: ", n-1)

N = int(input("Введите число N: "))
s = 1
while N >= s:
    print(s)
    s += 1

total = 0
N = int(input("Введите число N: "))
n = 0
while N >= n:
    total += n
    n += 1

print("Сумма чисел от 1 до N", total)

N = int(input("Введите число: "))
n = 1

while N >= 1:
    print(N)
    N -= 1

print("Старт")

# Без Decimal
total_cop = 0
while True:
    b = input("Введите сумму или «стоп»: ")
    if b.lower().strip() != "стоп":
        total_cop += int(round(float(b) * 100))
    else:
        break

print(f"В копилке: {total_cop / 100:.2f} руб")

# Без Decimal, про его существование я знаю. Интересно было посмотреть на логику.
total_cop = 0
shifts = 0
money_day_cop = 60000
while True:
    question = int(input("1 — смена, 2 — доход, 3 — ставка за смену ,4 — выход "))
    if question == 1:
        shifts += 1
        total_cop += money_day_cop
    elif question == 2:
        total = total_cop / 100
        print(f"Доход: {total:.2f} руб")
    elif question == 3:
        money_day_cop = int(round(float(input("Введите ставку за смену: ")) * 100))
    elif question == 4:
        print("Пока")
        break
    else:
        print("Не понял команду")

