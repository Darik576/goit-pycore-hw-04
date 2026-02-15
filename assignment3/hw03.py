import sys
from pathlib import Path
from colorama import Fore, Style, init

init(autoreset=True)


def show_directory_structure(path, level=0):
    for item in path.iterdir():
        indent = "  " * level

        if item.is_dir():
            print(f"{indent}{Fore.BLUE}📂 {item.name}{Style.RESET_ALL}")
            show_directory_structure(item, level + 1)
        else:
            print(f"{indent}{Fore.GREEN}📜 {item.name}{Style.RESET_ALL}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Помилка: потрібно передати шлях до директорії")
        print("Приклад: python hw03.py C:/Users/Artem/Desktop/test")
        sys.exit(1)

    dir_path = Path(sys.argv[1])

    if not dir_path.exists():
        print("Помилка: вказаний шлях не існує")
        sys.exit(1)

    if not dir_path.is_dir():
        print("Помилка: вказаний шлях не є директорією")
        sys.exit(1)

    print(f"Структура директорії: {dir_path}\n")
    show_directory_structure(dir_path)
