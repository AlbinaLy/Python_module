


TRANSLATIONS = {
    "uk": {
        "lang_name": "Українська",
        "input_numbers": "Введіть три числа a, b, c: ",
        "input_lang": "Введіть мову інтерфейсу: ",
        "data_saved": "Дані збережено в файл",
        "language_label": "Мова",
        "three_numbers": "Три числа a, b, c",
        "task_description": (
            "Додатні возвести в квадрат, а від’ємні залишити без змін, "
            "порівняти модулі отриманих чисел."
        )
    },
    "en": {
        "lang_name": "English",
        "input_numbers": "Enter three numbers a, b, c: ",
        "input_lang": "Enter interface language: ",
        "data_saved": "Data saved to file",
        "language_label": "Language",
        "three_numbers": "Three numbers a, b, c",
        "task_description": (
            "Square positive numbers, keep negative unchanged, "
            "compare the absolute values of the resulting numbers."
        )
    }
}


def translate(key: str, lang: str) -> str:
    """
    Проста функція перекладу тексту по ключу.
    Якщо мова невідома – використовується українська.
    """
    lang = lang.lower()
    if lang not in TRANSLATIONS:
        lang = "uk"
    return TRANSLATIONS[lang].get(key, key)


def transform_numbers(numbers):
    """
    Додатні числа зводить у квадрат, від’ємні залишає без змін.
    """
    result = []
    for x in numbers:
        if x > 0:
            result.append(x ** 2)
        else:
            result.append(x)
    return result


def compare_abs(numbers):
    """
    Порівнює модулі чисел.
    Формує рядок типу: |4| = |-4| < |9|
    """
    vals = [(x, abs(x)) for x in numbers]
    vals_sorted = sorted(vals, key=lambda t: t[1])

    groups = []
    current_group = [vals_sorted[0][0]]
    current_abs = vals_sorted[0][1]

    for value, a in vals_sorted[1:]:
        if a == current_abs:
            current_group.append(value)
        else:
            groups.append(current_group)
            current_group = [value]
            current_abs = a
    groups.append(current_group)

    parts = []
    for group in groups:
        group_parts = [f"|{v}|" for v in group]
        parts.append(" = ".join(group_parts))

    return " < ".join(parts)
