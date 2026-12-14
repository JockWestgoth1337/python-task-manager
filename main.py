"""Консольный менеджер задач."""


def add_task(tasks, title):
    """Добавляет задачу в список. Возвращает True, если задача добавлена."""
    title = title.strip()
    if not title:
        return False
    tasks.append({"title": title, "done": False})
    return True


def complete_task(tasks, number):
    """Отмечает задачу с номером number выполненной."""
    if 1 <= number <= len(tasks):
        tasks[number - 1]["done"] = True
        return True
    return False


def format_tasks(tasks):
    """Возвращает список задач в виде текста."""
    if not tasks:
        return "Список задач пуст."
    lines = []
    for i, task in enumerate(tasks, start=1):
        mark = "x" if task["done"] else " "
        lines.append(f"{i}. [{mark}] {task['title']}")
    return "\n".join(lines)


def get_help_text():
    """Возвращает описание команд программы."""
    return (
        "Команды программы:\n"
        "1 - добавить новую задачу\n"
        "2 - показать список задач\n"
        "3 - отметить задачу выполненной по номеру\n"
        "4 - показать эту справку\n"
        "0 - выйти из программы"
    )


def show_menu():
    print("\n=== Консольный менеджер задач ===")
    print("1. Добавить задачу")
    print("2. Показать задачи")
    print("3. Отметить задачу выполненной")
    print("4. Помощь")
    print("0. Выход")


def main():
    tasks = []
    while True:
        show_menu()
        choice = input("Введите номер пункта меню: ").strip()
        if choice == "1":
            title = input("Название задачи: ")
            if add_task(tasks, title):
                print("Задача добавлена.")
            else:
                print("Название не может быть пустым.")
        elif choice == "2":
            print(format_tasks(tasks))
        elif choice == "3":
            text = input("Номер задачи: ").strip()
            if text.isdigit() and complete_task(tasks, int(text)):
                print("Задача отмечена выполненной.")
            else:
                print("Задачи с таким номером нет.")
        elif choice == "4":
            print(get_help_text())
        elif choice == "0":
            print("Работа завершена.")
            break
        else:
            print("Неверный пункт меню. Введите число от 0 до 4.")


if __name__ == "__main__":
    main()
