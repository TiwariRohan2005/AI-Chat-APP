from database.db import get_db_connection

def save_message(user_id, role, content):
    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute(
        "INSERT INTO messages (user_id, role, content) VALUES (%s,%s,%s)",
        (user_id, role, content)
    )

    db.commit()
    cursor.close()
    db.close()

def get_messages(user_id):
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute(
        "SELECT role, content FROM messages WHERE user_id=%s ORDER BY id ASC",
        (user_id,)
    )

    data = cursor.fetchall()

    cursor.close()
    db.close()

    return data