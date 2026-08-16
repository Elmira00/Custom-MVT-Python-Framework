operations = [
    """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(150),
    email VARCHAR(150)
);
    """,
    """
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(150),
    price INTEGER,
    is_active INTEGER
);
    """,
]
