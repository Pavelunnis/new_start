
numbers = {'мама': '89115677898', 'работа': '89965439160', 'такси': '89210887898'}
print(numbers)
print('номер мамы:', numbers["мама"])

colors = {'небо': 'синий', 'трава': 'зелёная', 'солнце': 'жёлтый'}
print(colors['трава'])
print(colors.get('трава'))
# print(colors['облако']) Выдаст ошибку
print(colors.get('облако'))  # Выдаст None

project = {'язык': 'Python', 'задач': 3}
project_2 = {'цель': 'Смена работы'}
project['git'] = True
project['задач'] = 4
project.update(project_2)
print(len(project))
print(project)


basket = {'яблоки': 3, 'хлеб': 1, 'собака': 1, 'молоко': 2}
removed_items = basket.pop('собака')

print(basket.keys())
print(basket.values())
print(removed_items)

shifts = {'понедельник': 1, 'вторник': 1, 'среда': 0, 'четверг': 1, 'пятница': 0}
sum_days =sum(shifts.values())
workdays = len(shifts)
print('Количество отработаных дней', sum_days)
print('Дней в расписании', workdays)
print(f'Доход за неделю: {(sum_days*600):.2f} руб')