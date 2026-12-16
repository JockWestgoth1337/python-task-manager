"""Эксперимент Б: проверка целостности файла с помощью SHA-256."""
import hashlib
from pathlib import Path

path = Path(__file__).with_name("example.txt")


def sha256_of(file_path):
    return hashlib.sha256(file_path.read_bytes()).hexdigest()


path.write_text("Учебный текст для проверки целостности.", encoding="utf-8")
before = sha256_of(path)
print("SHA-256 до изменения:   ", before)

# изменяем один символ: точка в конце заменяется восклицательным знаком
path.write_text("Учебный текст для проверки целостности!", encoding="utf-8")
after = sha256_of(path)
print("SHA-256 после изменения:", after)
print("Значения совпадают:     ", before == after)
