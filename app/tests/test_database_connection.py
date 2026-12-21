from app.core.connection import get_connection

connection = get_connection()

try:
    with connection.cursor() as cursor:
        cursor.execute("SELECT current_database(), current_user;")

        result = cursor.fetchone()

        print(result)

finally:
    connection.close()