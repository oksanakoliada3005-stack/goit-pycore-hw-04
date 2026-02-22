# Імпорт модуля для роботи з аргументами командного рядка
import sys

# Модуль для роботи з файловою системою
from pathlib import Path

# Бібліотека для кольорового виводу в терміналі
from colorama import Fore, init


# автоматичне скидання кольору після print
init(autoreset=True)


def print_tree(path, indent=""):
    """
    Рекурсивна функція для виведення структури директорії.

    path — поточна директорія
    indent — відступ для красивого відображення вкладеності
    """

    # перебираємо всі файли та папки
    for item in path.iterdir():

        # якщо це директорія
        if item.is_dir():
            print(indent + Fore.BLUE + item.name + "/")

            # рекурсивно обходимо вкладену папку
            print_tree(item, indent + "    ")

        # якщо це файл
        else:
            print(indent + Fore.GREEN + item.name)


# точка входу в програму
if __name__ == "__main__":

    # перевірка чи переданий шлях
    if len(sys.argv) < 2:
        print("Вкажіть шлях до директорії")
        sys.exit()

    directory = Path(sys.argv[1])

    # перевірка існування
    if not directory.exists():
        print("Шлях не існує")

    # перевірка що це саме папка
    elif not directory.is_dir():
        print("Це не директорія")

    else:
        # друкуємо кореневу папку
        print(Fore.BLUE + directory.name + "/")

        # запускаємо рекурсивний обхід
        print_tree(directory)