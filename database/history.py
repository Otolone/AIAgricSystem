# database/history.py

from database.connection import get_connection


def get_consultation_history():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            final_diagnosis,
            final_confidence,
            consultation_date
        FROM consultation
        ORDER BY consultation_date DESC
        LIMIT 20
    """)

    rows = cur.fetchall()

    cur.close()
    conn.close()

    return rows