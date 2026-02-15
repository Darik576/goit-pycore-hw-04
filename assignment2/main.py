from pathlib import Path


def get_cats_info(path):
    cats = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                cat_id, name, age = line.strip().split(",")
                age = int(age)

                cat_info = {
                    "id": cat_id,
                    "name": name,
                    "age": age
                }

                cats.append(cat_info)

        return cats

    except FileNotFoundError:
        print("Помилка: файл не знайдено")
        return []
    except ValueError:
        print("Помилка: некоректні дані у файлі")
        return []


if __name__ == "__main__":
    file_path = Path(__file__).parent / "cats_file.txt"
    cats_info = get_cats_info(file_path)
    print(cats_info)
