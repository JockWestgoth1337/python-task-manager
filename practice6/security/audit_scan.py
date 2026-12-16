"""Поиск подозрительных ключевых слов в файлах проекта.

Значения НЕ выводятся: показываются только файл, номер строки и найденное слово.
Запуск из корня проекта: python practice6/security/audit_scan.py
"""
import os
import re
import sys
from pathlib import Path

KEYWORDS = ["PASSWORD", "TOKEN", "API_KEY", "SECRET", "PRIVATE_KEY"]
SKIP_DIRS = {".git", ".venv", "venv", "__pycache__", "node_modules", ".idea", ".vscode"}
TEXT_SUFFIXES = {".py", ".md", ".txt", ".json", ".yaml", ".yml", ".xml", ".html",
                 ".js", ".cfg", ".ini", ".toml", ".log", ".example", ""}
PATTERN = re.compile("|".join(KEYWORDS), re.IGNORECASE)
THIS_FILE = Path(__file__).resolve()


def scan(root):
    findings = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            path = Path(dirpath) / name
            if path.resolve() == THIS_FILE:
                continue
            if path.suffix.lower() not in TEXT_SUFFIXES and not name.startswith(".env"):
                continue
            try:
                lines = path.read_text(encoding="utf-8").splitlines()
            except (UnicodeDecodeError, OSError):
                continue
            for number, line in enumerate(lines, 1):
                match = PATTERN.search(line)
                if match:
                    findings.append((path.relative_to(root), number, match.group(0).upper()))
    return findings


def main(argv):
    root = Path(argv[1] if len(argv) > 1 else ".").resolve()
    findings = scan(root)
    if not findings:
        print("Подозрительных ключевых слов не найдено.")
        return 0
    for path, number, word in findings:
        print(f"{path}:{number}  {word}")
    print(f"Найдено совпадений: {len(findings)}. Проверьте каждое вручную.")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
