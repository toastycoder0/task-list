import os
import sys
from dotenv import load_dotenv
import mysql.connector

load_dotenv()

database_name = "list"
db = None

try:
    db = mysql.connector.connect(
        host=os.getenv("MYSQL_HOST"),
        port=os.getenv("MYSQL_PORT"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
    )

    cursor = db.cursor()

    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {database_name}")
    cursor.execute(f"USE {database_name}")

    create_table_query = """
    CREATE TABLE IF NOT EXISTS task (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(255) NOT NULL,
        is_completed BOOLEAN DEFAULT FALSE,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """
    cursor.execute(create_table_query)
    cursor.close()

    print("Base de datos conectada.")

except mysql.connector.Error as database_error:
    print(f"Error al inicializar la base de datos: {database_error}")
    sys.exit(1)
