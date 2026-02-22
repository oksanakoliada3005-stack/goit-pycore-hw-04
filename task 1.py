def total_salary(path):
    # змінні для накопичення суми та кількості записів
    total = 0
    count = 0

    try:
        # відкриваємо файл і читаємо построково
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                # розділяємо ім'я та зарплату
                name, salary = line.strip().split(",")
                total += int(salary)
                count += 1

        # якщо файл порожній
        if count == 0:
            return (0, 0)

        # обчислюємо середню зарплату
        average = total / count
        return (total, average)

    except FileNotFoundError:
        print("Файл не знайдено")
        return (0, 0)


# тестовий запуск
if __name__ == "__main__":
    total, average = total_salary("task 1. salary.txt")
    print("Загальна сума:", total)
    print("Середня зарплата:", average)