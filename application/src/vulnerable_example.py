import sqlite3

def get_user_by_name_insecure(username):
    connection = sqlite3.connect(":memory:")
    try:
        connection.execute(
            "CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT)"
        )
        # INTENTIONALLY INSECURE TRAINING EXAMPLE:
        # Never build SQL by concatenating untrusted input.
        query = "SELECT * FROM users WHERE username = '" + username + "'"
        cursor = connection.cursor()
        cursor.execute(query)
        return cursor.fetchall()
    finally:
        connection.close()
