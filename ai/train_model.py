# ai/train_model.py
import os
import sys

PROJECT_ROOT = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

import pickle
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder

from  knowledge_base.rules import RULES


def train_model():

    try:

        print("=" * 60)
        print("AI Agricultural Disease Model Training")
        print("=" * 60)

        # --------------------------------------------------
        # Build master symptom list
        # --------------------------------------------------

        all_symptoms = sorted(
            list(
                {
                    symptom
                    for rule in RULES
                    for symptom in rule["symptoms"]
                }
            )
        )

        print(f"\nTotal Symptoms: {len(all_symptoms)}")
        print("\nSymptoms:")
        for symptom in all_symptoms:
            print(f" - {symptom}")

        # --------------------------------------------------
        # Generate synthetic dataset
        # --------------------------------------------------

        dataset = []

        for rule in RULES:

            disease = rule["disease"]

            # Generate 50 examples per disease
            for _ in range(50):

                row = {
                    symptom: 0
                    for symptom in all_symptoms
                }

                for symptom in rule["symptoms"]:
                    row[symptom] = 1

                row["disease"] = disease

                dataset.append(row)

        # --------------------------------------------------
        # Convert to DataFrame
        # --------------------------------------------------

        df = pd.DataFrame(dataset)

        print("\nDataset Created Successfully")
        print(f"Rows    : {len(df)}")
        print(f"Columns : {len(df.columns)}")

        print("\nSample Data:")
        print(df.head())

        print("\nDisease Distribution:")
        print(df["disease"].value_counts())

        # --------------------------------------------------
        # Prepare Features and Labels
        # --------------------------------------------------

        X = df.drop(
            "disease",
            axis=1
        )

        y = df["disease"]

        encoder = LabelEncoder()

        y_encoded = encoder.fit_transform(y)

        print("\nEncoded Diseases:")
        for disease, code in zip(
            encoder.classes_,
            range(len(encoder.classes_))
        ):
            print(f"{code} -> {disease}")

        # --------------------------------------------------
        # Train Model
        # --------------------------------------------------

        print("\nTraining Random Forest Model...")

        model = RandomForestClassifier(
            n_estimators=100,
            random_state=42
        )

        model.fit(
            X,
            y_encoded
        )

        print("Training Completed Successfully.")

        # --------------------------------------------------
        # Save Model
        # --------------------------------------------------

        model_path = "ai/tomato_model.pkl"

        with open(
            model_path,
            "wb"
        ) as file:

            pickle.dump(
                (
                    model,
                    encoder,
                    all_symptoms
                ),
                file
            )

        # --------------------------------------------------
        # Verify Model File
        # --------------------------------------------------

        if os.path.exists(model_path):

            size = os.path.getsize(model_path)

            print("\nModel Saved Successfully")
            print(f"Location : {model_path}")
            print(f"Size     : {size} bytes")

            if size == 0:
                raise ValueError(
                    "Model file was created but is empty."
                )

        else:

            raise FileNotFoundError(
                f"Model file not found: {model_path}"
            )

        print("\nTraining Process Completed.")

    except Exception as e:

        print("\n" + "=" * 60)
        print("TRAINING FAILED")
        print("=" * 60)

        print(type(e).__name__)
        print(str(e))

        import traceback

        traceback.print_exc()


if __name__ == "__main__":
    train_model()