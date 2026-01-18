import mysql.connector
from mysql.connector import pooling

pool = pooling.MySQLConnectionPool(
    pool_name="app_pool",
    pool_size=5,
    host="localhost",
    user="root",
    password="VotreMdp",
    database="universite",
    autocommit=False
)

def get_conn():
    return pool.get_connection()
from db import get_conn
conn = get_conn()
print(conn.is_connected())
conn.close()
