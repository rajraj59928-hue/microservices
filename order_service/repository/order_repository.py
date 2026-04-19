from db_config import get_db_connection

def create_order(user_id, product, quantity):
    conn = get_db_connection("order_db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO orders (user_id, product, quantity) VALUES (%s, %s, %s)",
        (user_id, product, quantity)
    )
    conn.commit()
    cursor.close()
    conn.close()

def get_orders():
    conn = get_db_connection("order_db")
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM orders")
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data
