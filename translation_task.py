import os
import random

FILENAME = "vocab.txt"

default_vocab = {
    "Shift": "смена",
    "Report": "отчет",
    "Hours": "часы",
    "Rate": "ставка",
    "Total": "всего",
    "Save": "сохранить",
    "Open": "открыть",
    "Return": "вернуть",
    "While": "пока",
    "Error": "ошибка"
}


def load_vocab():  # Читает слова из файла. Если файла нет - возвращает стартовый набор.
    vocab = {}
    if os.path.exists(FILENAME):
        with open(FILENAME, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                eng, rus = line.split("\t", 1)
                vocab[eng] = rus
    else:
        vocab = dict(default_vocab)
    return vocab


def save_vocab(vocab):  # Записывает весь словарь в файл целиком.
    with open(FILENAME, "w", encoding="utf-8") as f:
        for eng, rus in vocab.items():
            f.write(f"{eng}\t{rus}\n")


def add_word(vocab):
    eng = input("Новое слово на английском: ").strip().lower()
    if eng == "":
        print("Пусто — не добавляю.")
        return
    if eng in vocab:
        print(f"Слово '{eng}' уже есть (перевод: {vocab[eng]}).")
        return
    rus = input("Перевод на русский: ").strip().lower()
    vocab[eng] = rus
    save_vocab(vocab)
    print(f"Слово '{eng} — {rus}' добавлено и сохранено в файл!")

vocab = load_vocab()

if not os.path.exists(FILENAME):
    save_vocab(vocab)  # при первом запуске сразу создаём файл

print("Тренажёр английских слов!")
print("(введи 'stop' в переводе, чтобы закончить)")
print("-" * 20)

correct = 0
total = 0

world_list = list(vocab.items())
random.shuffle(world_list)

for word, translation in world_list:
    print(f"Как будет '{word}' по-русски?")
    user_answer = input("Твой вариант: ").strip().lower()

    if user_answer == "stop":
        break

    total += 1
    if user_answer == translation:
        print("Верно! 🎉")
        correct += 1
    else:
        print(f"Не совсем. Правильный вариант: {translation}")
    print("-" * 20)

print(f"Результат: {correct} из {total}")

answer = input("Добавить новое слово? (да/нет): ").strip().lower()
if answer == "да":
    add_word(vocab)