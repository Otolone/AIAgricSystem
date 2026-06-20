# diagnosis.py

from rules import rules


def diagnose(symptoms):

    best_match = None
    highest_score = 0

    for rule in rules:

        matched = sum(
            symptom in symptoms
            for symptom in rule["symptoms"]
        )

        total = len(rule["symptoms"])

        confidence = (
            matched / total
        ) * 100

        if confidence > highest_score:

            highest_score = confidence

            best_match = rule["disease"]

    return best_match, round(highest_score, 2)