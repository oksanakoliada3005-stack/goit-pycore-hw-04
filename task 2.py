def get_cats_info(path):
    cats = []

    try:
        # відкриваємо файл
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                cat_id, name, age = line.strip().split(",")

                # створюємо словник для кожного кота
                cats.append({
                    "id": cat_id,
                    "name": name,
                    "age": age
                })

    except FileNotFoundError:
        print("Файл не знайдено")
        return []

    return cats


# тестовий запуск
if __name__ == "__main__":
    cats_info = get_cats_info("task 2. cats.txt")
    print(cats_info)