import mysql.connector
from config import *

def get_connection():

    return mysql.connector.connect(
        host=MYSQL_HOST,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD,
        database=MYSQL_DATABASE
    )


if __name__ == "__main__":

    conn = get_connection()

    if conn.is_connected():
        print("✅ MySQL Connected Successfully")
        conn.close()