import psycopg
from app.schemas.email_update_model import EmailUpdate

from app.core.config import (
    DB_HOST,
    DB_NAME,
    DB_PORT,
    DB_PASSWORD,
    DB_USER,
)


def get_connection():

        connection = psycopg.connect(
            host=DB_HOST,
            port=DB_PORT,
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
        )


        return connection


def create_email(email):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO emails (sender, recipient, subject, body)
        VALUES (%s, %s, %s, %s)
        """,
        (
            email.sender,
            email.recipient,
            email.subject,
            email.body
        )
    )

    connection.commit()

    cursor.close()
    connection.close()




def get_emails():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT * FROM emails
        """
    )

    emails = cursor.fetchall()

    cursor.close()
    connection.close()

    return emails


def update_email(email_id: int, email: EmailUpdate):

    connection = get_connection()
    cursor = connection.cursor()

    update_data = email.model_dump(exclude_unset=True)

    if not update_data:
        return None

    set_clause = ", ".join(
        f"{column} = %s" for column in update_data
    )

    values = list(update_data.values())
    values.append(email_id)

    query = f"""
        UPDATE emails
        SET {set_clause}
        WHERE id = %s
        RETURNING *
    """

    cursor.execute(query, values)

    updated_email = cursor.fetchone()

    connection.commit()

    cursor.close()
    connection.close()

    return updated_email



def delete_email(email_id):
    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        DELETE FROM emails
        WHERE id = %s;
        """,
        (email_id,)
    )

    connection.commit()

    cursor.close()
    connection.close()





