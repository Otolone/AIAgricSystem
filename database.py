# database.py

import psycopg2


def connect_db():

    return psycopg2.connect(
        host="localhost",
        database="expert_system",
        user="postgres",
        password="your_password"
    )


def save_consultation(diagnosis):

    conn = connect_db()

    cursor = conn.cursor()

    query = """
    INSERT INTO consultation(
        diagnosis,
        consultation_date
    )
    VALUES(
        %s,
        CURRENT_TIMESTAMP
    )
    """

    cursor.execute(
        query,
        (diagnosis,)
    )

    conn.commit()

    cursor.close()

    conn.close()