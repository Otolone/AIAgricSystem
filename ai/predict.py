# ai/predict.py

import os
import pickle
import pandas as pd


MODEL_PATH = "ai/tomato_model.pkl"


def load_model():
    """
    Load the trained Random Forest model.
    """

    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(
            f"Model file not found: {MODEL_PATH}\n"
            "Please run train_model.py first."
        )

    if os.path.getsize(MODEL_PATH) == 0:
        raise ValueError(
            f"Model file is empty: {MODEL_PATH}\n"
            "Please retrain the model."
        )

    with open(MODEL_PATH, "rb") as file:
        model, encoder, all_symptoms = pickle.load(file)

    return model, encoder, all_symptoms


# Load model once when module starts
model, encoder, all_symptoms = load_model()


def predict_disease(symptoms):
    """
    Predict tomato disease from selected symptoms.

    Parameters
    ----------
    symptoms : list[str]

    Returns
    -------
    tuple
        (disease_name, confidence_percentage)
    """

    # Create feature dictionary
    row = {
        symptom: (
            1 if symptom in symptoms else 0
        )
        for symptom in all_symptoms
    }

    # Convert to DataFrame
    X = pd.DataFrame([row])

    # Prediction
    prediction = model.predict(X)

    disease = encoder.inverse_transform(
        prediction
    )[0]

    # Probability
    confidence = (
        max(
            model.predict_proba(X)[0]
        )
        * 100
    )

    return disease, round(confidence, 2)


if __name__ == "__main__":

    sample_symptoms = [
        "yellow_leaves",
        "brown_spots",
        "concentric_rings"
    ]

    disease, confidence = predict_disease(
        sample_symptoms
    )

    print("\nPrediction Test")
    print("-" * 40)
    print(f"Disease   : {disease}")
    print(f"Confidence: {confidence}%")