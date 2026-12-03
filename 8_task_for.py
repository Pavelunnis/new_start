n = int(input("Введите число: "))
for i in range(1, n + 1):
    print(i)

n = int(input("Введите сколько раз выбирать число: "))
sumX = 0

for i in range(1, n + 1):
    sumX += int(input('Введите число: '))

averageY = sumX / n

print(f"Сумма чисел {sumX} ")
print(f"Среднее арифметическое {averageY:.2f}")

salaries = [1200, 1500, 900, 1300, 1100, 1400, 1600]
max_number = salaries[0]

for i in salaries:
    print(i)
    if i > max_number:
        max_number = i

print(max_number)

n = int(input("Введите число: "))

for i in range(1, 11):
    print(f"{n}*{i}={n * i}")

sum_shifts = 0

shifts_by_day = {
    'Пн': 2,
    'Вт': 1,
    'Ср': 3,
    'Чт': 2,
    'Пт': 0,
    'Сб': 1,
    'Вс': 1
}

for day, shifts in shifts_by_day.items():
    print(f"{day}:{shifts}")
    sum_shifts += shifts

print(f"Всего смен: {sum_shifts}")
