from vision.image_predict import predict_image

from knowledge_base.rules import RULES


def diagnose_from_image(image_path):

    disease, confidence = predict_image(
        image_path
    )

    for rule in RULES:

        if rule["disease"] == disease:

            return {

                "disease":
                    disease,

                "confidence":
                    confidence,

                "description":
                    rule["description"],

                "treatment":
                    rule["treatment"]

            }

    return {

        "disease": disease,

        "confidence": confidence,

        "description": "No description available.",

        "treatment": "No treatment available."
    }