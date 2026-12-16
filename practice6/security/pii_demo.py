"""Минимизация и обезличивание персональных данных на вымышленных значениях."""
import hashlib

DEMO_SALT = "demo-salt"  # вымышленная соль только для учебного примера


def mask_phone(phone):
    """Маскирование: скрыть все цифры, кроме двух последних."""
    total = sum(ch.isdigit() for ch in phone)
    seen = 0
    result = []
    for ch in phone:
        if ch.isdigit():
            seen += 1
            result.append(ch if seen > total - 2 else "*")
        else:
            result.append(ch)
    return "".join(result)


def pseudonymize(name):
    """Псевдонимизация: заменить имя устойчивым обозначением (с солью)."""
    digest = hashlib.sha256((DEMO_SALT + name).encode("utf-8")).hexdigest()
    return "user_" + digest[:8]


def generalize_age(age):
    """Генерализация: точный возраст заменяется диапазоном."""
    low = age // 10 * 10
    return f"{low}-{low + 9}"


def main():
    record = {
        "ФИО": "Тестов Тест Тестович",
        "телефон": "+7 (900) 000-12-34",
        "email": "test.user@example.com",
        "возраст": 34,
        "город": "Город N",
        "обращение": "Не работает кнопка отправки формы",
        "id": 1,
    }
    print("Исходная запись:", record)
    safe = {
        "id": record["id"],
        "пользователь": pseudonymize(record["ФИО"]),
        "телефон": mask_phone(record["телефон"]),
        "возраст": generalize_age(record["возраст"]),
        "город": record["город"],
        "обращение": record["обращение"],
    }  # поле email удалено как ненужное
    print("Обезличенная запись:", safe)


if __name__ == "__main__":
    main()
