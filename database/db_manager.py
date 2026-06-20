from .connection import get_connection


class DatabaseManager:

    def create_tables(self):

        conn = get_connection()
        cur = conn.cursor()

        with open("database/schema.sql", "r") as file:
            cur.execute(file.read())

        conn.commit()

        cur.close()
        conn.close()