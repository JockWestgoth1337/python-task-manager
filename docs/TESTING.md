# Тестирование

Назад: [README](../README.md) · См. также: [установка](INSTALL.md), [история изменений](../CHANGELOG.md)

## Что проверяется

Автоматические тесты (`test_main.py`, модуль `unittest`) проверяют функции из `main.py`:

- `add_task` — добавление задачи и отказ при пустом названии;
- `complete_task` — отметка выполненной и обработка неверных номеров;
- `format_tasks` — текстовое представление списка;
- `get_help_text` — наличие в справке заголовка и описания выхода.

Консольное меню (`show_menu`, `main`) тестами не покрыто и проверяется вручную по [руководству пользователя](USER_GUIDE.md).

## Как запустить

Из корневой папки проекта:

```powershell
python -m unittest -v
```

## Ожидаемый результат

```text
test_add_empty_task (test_main.TaskManagerTests.test_add_empty_task) ... ok
test_add_task (test_main.TaskManagerTests.test_add_task) ... ok
test_complete_task (test_main.TaskManagerTests.test_complete_task) ... ok
test_complete_wrong_number (test_main.TaskManagerTests.test_complete_wrong_number) ... ok
test_format_empty (test_main.TaskManagerTests.test_format_empty) ... ok
test_format_tasks (test_main.TaskManagerTests.test_format_tasks) ... ok
test_help_text (test_main.TaskManagerTests.test_help_text) ... ok

----------------------------------------------------------------------
Ran 7 tests

OK
```

Время выполнения в строке `Ran 7 tests in ...` у вас может отличаться.

## Если тест завершился ошибкой

1. Прочитайте сообщение: строка `FAIL` или `ERROR` показывает название теста, а ниже — ожидаемое и фактическое значение.
2. Убедитесь, что тесты запущены из корневой папки проекта (иначе возможна ошибка `No module named 'main'`).
3. Проверьте, что вы не изменили `main.py`: сравните файл с версией в репозитории командой `git diff`.
4. Если ошибка появилась после ваших изменений, верните файл командой `git restore main.py` и внесите правку заново.

## Примеры тестовых случаев

| Тест | Входные данные | Ожидаемый результат | Фактический результат |
|---|---|---|---|
| `test_add_task` | `add_task([], "Купить хлеб")` | `True`, в списке 1 задача, `done = False` | Совпадает, тест пройден |
| `test_add_empty_task` | `add_task([], "   ")` | `False`, список остаётся пустым | Совпадает, тест пройден |
| `test_complete_wrong_number` | `complete_task` с номерами `5` и `0` при одной задаче | `False` в обоих случаях | Совпадает, тест пройден |
| `test_format_empty` | `format_tasks([])` | `Список задач пуст.` | Совпадает, тест пройден |
| `test_format_tasks` | две задачи, вторая выполнена | `1. [ ] Первая` и `2. [x] Вторая` | Совпадает, тест пройден |
