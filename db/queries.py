CREATE_TABLE_TASK = """
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task TEXT NOT NULL,
        completed INTEGER DEFAULT 0
    )
"""

INSERT_TASK = "INSERT INTO tasks (task) VALUES (?)"

SELECT_TASKS = "SELECT id, task, completed FROM tasks"
