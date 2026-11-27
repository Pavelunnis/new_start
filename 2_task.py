from decimal import Decimal

# При изучении float не забываем про тонкости хранения
rate = 500.50
hours = 8.5
income = rate * hours

print(f"Ставка: {rate}")
print(f"Часы: {hours}")
print(f"Доход: {income}")

# Покажем, что иногда float даёт «странные» хвосты
a = 0.1
b = 0.2
c = a + b
print(f"{a} + {b} = {c}")
# Быстро не значит качественно
print(c)
print(round(c, 2))

# А так же такое
print(round(2.5))
print(round(3.5))

# Можно настроить просто и красиво через f-строки
money = 15323.22421545
print(f"Твой доход: {money:.2f} руб.")

# Для финансовых отчетов, где важна каждая цифра, используем модуль Decimal

a = Decimal('0.1')
b = Decimal('0.1')
c = a + b
print(c)

