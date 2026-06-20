from database.connection import get_connection


def diagnose(symptoms):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        SELECT
            d.name,
            d.description,
            d.treatment,
            ARRAY_AGG(s.symptom_name)
        FROM disease d
        JOIN rule r
            ON d.id = r.disease_id
        JOIN rule_symptom rs
            ON r.id = rs.rule_id
        JOIN symptom s
            ON rs.symptom_id = s.id
        GROUP BY
            d.name,
            d.description,
            d.treatment
        """
    )

    diseases = cur.fetchall()

    best_match = None
    best_confidence = 0

    for disease_name, description, treatment, db_symptoms in diseases:

        matches = len(
            set(symptoms).intersection(
                set(db_symptoms)
            )
        )

        confidence = (
            matches / len(db_symptoms)
        ) * 100

        if confidence > best_confidence:

            best_confidence = confidence

            best_match = {
                "disease": disease_name,
                "description": description,
                "treatment": treatment,
                "confidence": round(confidence, 2)
            }

    cur.close()
    conn.close()

    return best_match