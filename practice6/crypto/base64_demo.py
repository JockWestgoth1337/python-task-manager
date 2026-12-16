"""Эксперимент А: кодирование Base64 (это не шифрование)."""
import base64

original = "Учебный проект"
encoded = base64.b64encode(original.encode("utf-8")).decode("ascii")
decoded = base64.b64decode(encoded).decode("utf-8")

print("Исходная строка:   ", original)
print("Base64:            ", encoded)
print("Восстановленная:   ", decoded)
print("Совпадает:         ", original == decoded)
