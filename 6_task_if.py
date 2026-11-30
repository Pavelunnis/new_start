how_years = int(input("Введите свой возраст: "))
if how_years < 18:
    print("Доступ запрещен, вам меньше 18 лет")
else:
    print("Доступ разрешен")


numb = int(input("Введите число: "))
if numb % 2 == 0:
    print(f'Число {numb}: четное')  # Можно через f-строку
else:
    print("Число", numb, "нечетное")  # Можно перечислением



howm_money = int(input("Введите ставку за смену: "))
if howm_money > 0:
    print(f"Ваша ставка : {howm_money:.2f} руб")
elif howm_money < 0:
    print("Ошибка, ваша ставка не может быть отрицательной")
else:
    print("Ставка равна нулю — вы работаете бесплатно?")


score = int(input("Введите оценку от 0 до 100: "))

if score > 100 or score < 0:
    print("Ошибка ввода")
elif score >= 85:
    print("Отлично")
elif score >= 70:
    print("Хорошо")
elif score >= 50:
    print("Удовлетворительно")
else:
    print("Неуд")

balance = 1000
users = {'Павел': '1234', 'мама': '5555'}
name = input("Введите имя: ")
password = input("Введите пароль: ")

if users.get(name) is None:
    print('Пользователь не найден')
elif users.get(name) != password:
    print("Неверный пароль")
else:
    print("Добро пожаловать", name)
    expenses = int(input("Сколько хотите потратить"))
    if expenses > balance:
        print(f"Недостаточно средств {expenses-balance:.2f} руб")
    else:
        balance -= expenses
        print(f"Можно снять, остаток {balance:.2f} руб")

