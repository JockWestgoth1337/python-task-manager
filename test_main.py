import unittest

from main import add_task, complete_task, format_tasks, get_help_text


class TaskManagerTests(unittest.TestCase):
    def test_add_task(self):
        tasks = []
        self.assertTrue(add_task(tasks, "Купить хлеб"))
        self.assertEqual(len(tasks), 1)
        self.assertFalse(tasks[0]["done"])

    def test_add_empty_task(self):
        tasks = []
        self.assertFalse(add_task(tasks, "   "))
        self.assertEqual(tasks, [])

    def test_complete_task(self):
        tasks = []
        add_task(tasks, "Сделать практику")
        self.assertTrue(complete_task(tasks, 1))
        self.assertTrue(tasks[0]["done"])

    def test_complete_wrong_number(self):
        tasks = []
        add_task(tasks, "Сделать практику")
        self.assertFalse(complete_task(tasks, 5))
        self.assertFalse(complete_task(tasks, 0))

    def test_format_empty(self):
        self.assertEqual(format_tasks([]), "Список задач пуст.")

    def test_format_tasks(self):
        tasks = []
        add_task(tasks, "Первая")
        add_task(tasks, "Вторая")
        complete_task(tasks, 2)
        self.assertEqual(format_tasks(tasks), "1. [ ] Первая\n2. [x] Вторая")

    def test_help_text(self):
        text = get_help_text()
        self.assertIn("Команды программы", text)
        self.assertIn("0 - выйти из программы", text)


if __name__ == "__main__":
    unittest.main()
