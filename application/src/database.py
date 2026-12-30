import sqlite3

def get_user_by_name(username):
    connection = sqlite3.connect(":memory:")
    try:
        connection.execute(
            "CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT)"
        )
        connection.execute(
            "INSERT INTO users (username) VALUES (?)", ("ali",)
        )
        cursor = connection.cursor()
        # Parameterized SQL keeps user input separate from SQL syntax.
        cursor.execute(
            "SELECT * FROM users WHERE username = ?", (username,)
        )
        return cursor.fetchall()
    finally:
        connection.close()
