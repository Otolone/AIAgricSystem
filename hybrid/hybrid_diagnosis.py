# hybrid/hybrid_diagnosis.py

from inference.diagnosis import diagnose
from ai.predict import predict_disease


def hybrid_diagnose(symptoms):

    # Rule-Based Diagnosis
    rule_result = diagnose(symptoms)

    rule_disease = rule_result["disease"]
    rule_confidence = rule_result["confidence"]

    # AI Diagnosis
    ai_disease, ai_confidence = predict_disease(
        symptoms
    )

    # Agreement Check
    agreement = (
        rule_disease == ai_disease
    )

    # Hybrid Confidence Calculation
    if agreement:

        final_disease = rule_disease

        confidence = (
            rule_confidence +
            ai_confidence
        ) / 2

    else:

        # Select diagnosis with higher confidence
        if rule_confidence >= ai_confidence:

            final_disease = rule_disease

        else:

            final_disease = ai_disease

        confidence = (
            rule_confidence +
            ai_confidence
        ) / 4

    return {

        "final_diagnosis": final_disease,

        "rule_based_result": rule_disease,

        "rule_confidence": round(
            rule_confidence, 2
        ),

        "ai_result": ai_disease,

        "ai_confidence": round(
            ai_confidence, 2
        ),

        "agreement": agreement,

        "confidence": round(
            confidence, 2
        ),

        "description": rule_result[
            "description"
        ],

        "treatment": rule_result[
            "treatment"
        ]
    }