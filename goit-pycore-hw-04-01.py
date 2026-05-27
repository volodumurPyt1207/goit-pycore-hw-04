


def total_salary(path: str) -> tuple[float, float]:

    try:
        with open(path, encoding="utf-8") as file:
            salaries = []

            for line_num, line in enumerate(file, start=1):
                line = line.strip()
                if not line:          # пропускаємо порожні рядки
                    continue

                parts = line.split(",")
                if len(parts) != 2:
                    raise ValueError(
                        f"Рядок {line_num}: очікується формат 'Ім'я,зарплата', "
                        f"отримано: '{line}'"
                    )

                try:
                    salaries.append(float(parts[1]))
                except ValueError:
                    raise ValueError(
                        f"Рядок {line_num}: зарплата '{parts[1]}' не є числом."
                    )

        if not salaries:
            return (0, 0)

        total   = sum(salaries)
        average = total / len(salaries)
        return (total, average)

    except FileNotFoundError:
        raise FileNotFoundError(f"Файл не знайдено: '{path}'")



if __name__ == "__main__":
    import os

    path = os.path.join(os.path.dirname(__file__), "salaries.txt")
    total, average = total_salary(path)
    print(f"Загальна сума заробітної плати: {total:.0f}, "
          f"Середня заробітна плата: {average:.0f}")
