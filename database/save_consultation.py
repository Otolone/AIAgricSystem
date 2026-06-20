# database/save_consultation.py

from database.connection import get_connection


def save_consultation(result):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO consultation(
            rule_diagnosis,
            rule_confidence,
            ai_diagnosis,
            ai_confidence,
            final_diagnosis,
            final_confidence
        )
        VALUES(%s,%s,%s,%s,%s,%s)
    """,
    (
        result["rule_based_result"],
        result["rule_confidence"],
        result["ai_result"],
        result["ai_confidence"],
        result["final_diagnosis"],
        result["confidence"]
    ))
    
    cur.execute(
    """
    INSERT INTO consultation(

        rule_diagnosis,
        rule_confidence,

        ai_diagnosis,
        ai_confidence,

        final_diagnosis,
        final_confidence,

        image_prediction,
        image_confidence

    )

    VALUES(
        %s,%s,%s,%s,%s,%s,%s,%s
    )
    """,

    (

        result.get("rule_based_result"),

        result.get("rule_confidence"),

        result.get("ai_result"),

        result.get("ai_confidence"),

        result.get("final_diagnosis"),

        result.get("confidence"),

        result.get("image_prediction"),

        result.get("image_confidence")

    )
)
    
    conn.commit()

    cur.close()
    conn.close()