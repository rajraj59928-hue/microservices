import mysql.connector

def get_db_connection(db_name):
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="vtu28740",
        database=db_name
    )
