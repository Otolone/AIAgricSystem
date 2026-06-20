import psycopg2


def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="aiagric_system",
        user="aiagric_user",
        password="password"
    )
    