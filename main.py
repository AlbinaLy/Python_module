

import os
from my_module import transform_numbers, compare_abs, translate

DATA_FILE = "MyData.txt"


def read_data(filename):
    """
    Читає три числа і мову з файлу.
    Формат:
    1-й рядок: a b c
    2-й рядок: lang (uk/en)
    """
    if not os.path.exists(filename):
        return None

    try:
        with open(filename, "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f if line.strip()]

        if len(lines) < 2:
            return None

        parts = lines[0].split()
        if len(parts) != 3:
            return None

        a, b, c = map(float, parts)
        lang = lines[1].strip().lower()

        return (a, b, c, lang)
    except Exception:
        return None


def write_data(filename, a, b, c, lang):
    """
    Записує три числа і мову в файл.
    """
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"{a} {b} {c}\n")
        f.write(f"{lang}\n")


def main():
    data = read_data(DATA_FILE)

    # Випадок 1 — файла немає або дані некоректні
    if data is None:
        lang = "uk"
        nums_str = input(translate("input_numbers", lang))
        parts = nums_str.split()
        a, b, c = map(float, parts)

        lang_input = input(translate("input_lang", lang)).strip().lower()
        if lang_input not in ("uk", "en"):
            lang_input = "uk"

        write_data(DATA_FILE, a, b, c, lang_input)
        print(f"{translate('data_saved', lang_input)} {DATA_FILE}")
        return  # завершити роботу, як в прикладі 1

    # Випадок 2 — файл прочитано успішно
    a, b, c, lang = data
    if lang not in ("uk", "en"):
        lang = "uk"

    print(f"{translate('language_label', lang)}: {translate('lang_name', lang)}")
    print(f"{translate('three_numbers', lang)}: {int(a)} {int(b)} {int(c)}")
    print(translate("task_description", lang))

    nums = [a, b, c]
    transformed = transform_numbers(nums)

    printed = []
    for x in transformed:
        printed.append(str(int(x)) if float(x).is_integer() else str(x))
    print(" ".join(printed))

    compare_str = compare_abs(transformed)
    print(compare_str)


if __name__ == "__main__":
    main()
