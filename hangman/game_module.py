import random

# === глобальные переменные ===
WORDS = []
secret_word = ""
hint = ""
display = []
wrong_attempts = 0
MAX_ATTEMPTS = 6
WORDS_FILE = "words.txt"
GALLOWS_TEMPLATE = "gallows/stage{}.txt"


def load_words():
    """Загружает пары (слово, подсказка) из WORDS_FILE в WORDS."""
    global WORDS
    WORDS.clear()
    with open(WORDS_FILE, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if ":" in line:
                w, d = line.split(":", 1)
                WORDS.append((w.strip().lower(), d.strip()))
            else:
                WORDS.append((line.strip().lower(), ""))


def choose_word():
    """Выбирает случайное слово и инициализирует display."""
    global secret_word, hint, display
    secret_word, hint = random.choice(WORDS)
    display = ["_"] * len(secret_word)


def show_hint():
    """Печатает подсказку."""
    print("Подсказка:", hint)


def show_word():
    """Печатает текущее состояние отгадываемого слова."""
    print(" ".join(display))


def request_letter():
    """Запрашивает букву у игрока."""
    return input("Введите букву: ").strip().lower()


def check_letter(letter):
    """Обрабатывает введённую букву: открывает её в display или увеличивает wrong_attempts."""
    global wrong_attempts
    if letter in secret_word:
        for i, ch in enumerate(secret_word):
            if ch == letter:
                display[i] = letter
    else:
        wrong_attempts += 1
        draw_gallows(wrong_attempts)


def draw_gallows(n):
    """Читает файл gallows/stage{n}.txt и печатает его содержимое."""
    try:
        with open(GALLOWS_TEMPLATE.format(n), encoding="utf-8") as f:
            print(f.read())
    except FileNotFoundError:
        pass


def is_victory():
    return "_" not in display


def is_defeat():
    return wrong_attempts >= MAX_ATTEMPTS


def final_message():
    if is_victory():
        print("Поздравляю! Вы угадали слово:", secret_word)
    else:
        print("Вы проиграли! Загаданное слово было:", secret_word)


def run():
    """Главная функция запуска игры — её вызываем из main.py"""
    load_words()
    choose_word()
    show_hint()
    show_word()
    while not is_victory() and not is_defeat():
        letter = request_letter()
        if letter:
            check_letter(letter)
            show_word()
    final_message()
