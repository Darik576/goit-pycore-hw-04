from pathlib import Path


def total_salary(path):
    try:
        total = 0
        count = 0

        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                name, salary = line.strip().split(",")
                total += int(salary)
                count += 1

        if count == 0:
            return 0, 0

        average = total / count
        return total, average

    except FileNotFoundError:
        print("Помилка: файл не знайдено")
        return 0, 0
    except ValueError:
        print("Помилка: некоректні дані у файлі")
        return 0, 0


if __name__ == "__main__":
    file_path = Path(__file__).parent / "salaries.txt"
    total, average = total_salary(file_path)

    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")