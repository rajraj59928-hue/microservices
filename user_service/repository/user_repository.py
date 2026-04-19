from db_config import get_db_connection

def create_user(name, email):
    conn = get_db_connection("user_db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO users (name, email) VALUES (%s, %s)",
        (name, email)
    )
    conn.commit()
    cursor.close()
    conn.close()

def get_users():
    conn = get_db_connection("user_db")
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users")
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data
