from database.connection import get_connection
from knowledge_base.rules import RULES


def seed_database():

    conn = get_connection()
    cur = conn.cursor()

    for rule_data in RULES:

        disease_name = rule_data["disease"]
        description = rule_data["description"]
        treatment = rule_data["treatment"]

        cur.execute(
            """
            INSERT INTO disease(
                name,
                description,
                treatment
            )
            VALUES(%s,%s,%s)
            ON CONFLICT(name)
            DO UPDATE
            SET
                description = EXCLUDED.description,
                treatment = EXCLUDED.treatment
            RETURNING id
            """,
            (
                disease_name,
                description,
                treatment
            )
        )

        disease_id = cur.fetchone()[0]

        cur.execute(
            """
            INSERT INTO rule(disease_id)
            VALUES(%s)
            RETURNING id
            """,
            (disease_id,)
        )

        rule_id = cur.fetchone()[0]

        for symptom in rule_data["symptoms"]:

            cur.execute(
                """
                INSERT INTO symptom(symptom_name)
                VALUES(%s)
                ON CONFLICT(symptom_name)
                DO NOTHING
                """,
                (symptom,)
            )

            cur.execute(
                """
                SELECT id
                FROM symptom
                WHERE symptom_name=%s
                """,
                (symptom,)
            )

            symptom_id = cur.fetchone()[0]

            cur.execute(
                """
                INSERT INTO rule_symptom(
                    rule_id,
                    symptom_id
                )
                VALUES(%s,%s)
                ON CONFLICT
                DO NOTHING
                """,
                (
                    rule_id,
                    symptom_id
                )
            )

    conn.commit()

    cur.close()
    conn.close()

    print("Knowledge base successfully loaded into PostgreSQL.")