"""Учебная демонстрация: небезопасная и безопасная работа с SQL (SQLite в памяти)."""
import sqlite3


def create_db():
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT NOT NULL)")
    cur.executemany("INSERT INTO users (name) VALUES (?)",
                    [("Alice Example",), ("Bob Example",)])
    conn.commit()
    return conn


def unsafe_query_text(username):
    """НЕБЕЗОПАСНО: ввод склеивается с SQL. Строка только показывается, не выполняется."""
    return "SELECT name FROM users WHERE name = '" + username + "'"


def safe_find(conn, username):
    """БЕЗОПАСНО: параметризованный запрос, ввод всегда остаётся данными."""
    cur = conn.cursor()
    cur.execute("SELECT name FROM users WHERE name = ?", (username,))
    return [row[0] for row in cur.fetchall()]


def main():
    conn = create_db()
    tests = ["Alice Example", "Nobody", "O'Brien", "x' OR '1'='1"]
    for value in tests:
        print(f"Ввод: {value!r}")
        print(f"  небезопасный текст запроса (НЕ выполняется): {unsafe_query_text(value)}")
        print(f"  безопасный поиск: {safe_find(conn, value)}")
    conn.close()


if __name__ == "__main__":
    main()
