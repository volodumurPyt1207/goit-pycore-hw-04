
def get_cats_info(path: str) -> list[dict]:
    try:
        cats = []

        with open(path, encoding="utf-8") as file:
            for line_num, line in enumerate(file, start=1):
                line = line.strip()
                if not line:           
                    continue

                parts = line.split(",")
                if len(parts) != 3:
                    raise ValueError(
                        f"Рядок {line_num}: очікується формат 'id,ім'я,вік', "
                        f"отримано: '{line}'"
                    )

                cat_id, name, age = parts
                cats.append({"id": cat_id, "name": name, "age": age})

        return cats

    except FileNotFoundError:
        raise FileNotFoundError(f"Файл не знайдено: '{path}'")


cats_info = get_cats_info("goit-pycore-hw-04\cats.txt")
print(cats_info)

   