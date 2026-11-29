products = [input("Введите продукт:"), input("Введите продукт:"), input("Введите продукт:")]
print("Первый в списке:", products[0], "Весь список:", products)

numbers = [10, 25, 30, 45, 50]
print(f"сумма: {sum(numbers)}")  # сумма чисел в списке
print("Количество:", len(numbers))  # Количество элементов списка
print(f"Макс. число: {max(numbers)}")  # Максимальное число

tasks = ['учиться', 'спать']
tasks.append('прогулка')  # Добавление в конец списка
tasks.insert(0, 'завтрак')
print(tasks, "\n Всего дел", len(tasks))

tools = ['молоток', 'клавиатура', 'отвертка', 'мышь', ]
print('До', tools)
tools.pop(-2)
print('После', tools)

score = [int(input("Оценка 1")), int(input("Оценка 2")), int(input("Оценка 3"))]
sum_num = sum(score) / len(score)
print(f"Средний бал: {sum_num:.2f}")
