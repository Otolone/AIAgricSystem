# evaluation/evaluate.py
import os
import sys

PROJECT_ROOT = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

import time

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    classification_report
)

from ai.predict import predict_disease


def evaluate_model():

    # Test Dataset

    test_cases = [

        (
            [
                "yellow_leaves",
                "brown_spots",
                "concentric_rings"
            ],
            "Early Blight"
        ),

        (
            [
                "dark_lesions",
                "water_soaked_lesions",
                "high_humidity"
            ],
            "Late Blight"
        ),

        (
            [
                "yellow_spots",
                "olive_green_mold"
            ],
            "Leaf Mold"
        ),

        (
            [
                "gray_center_spots",
                "dark_margins",
                "yellowing_leaves"
            ],
            "Septoria Leaf Spot"
        ),

        (
            [
                "yellow_speckles",
                "leaf_webbing",
                "dry_leaves"
            ],
            "Spider Mites"
        ),

        (
            [
                "circular_brown_lesions",
                "concentric_rings",
                "defoliation"
            ],
            "Target Spot"
        ),

        (
            [
                "mottled_leaves",
                "leaf_distortion",
                "stunted_growth"
            ],
            "Tomato Mosaic Virus"
        ),

        (
            [
                "leaf_curling",
                "yellow_leaves",
                "stunted_growth"
            ],
            "Tomato Yellow Leaf Curl Virus"
        ),

        (
            [
                "green_leaves",
                "no_spots",
                "normal_growth"
            ],
            "Healthy Tomato Plant"
        ),

        (
            [
                "small_dark_spots",
                "yellow_halo",
                "leaf_drop"
            ],
            "Bacterial Spot"
        )
    ]

    y_true = []
    y_pred = []

    start_time = time.perf_counter()

    for symptoms, expected in test_cases:

        prediction, confidence = predict_disease(
            symptoms
        )

        y_true.append(expected)
        y_pred.append(prediction)

    end_time = time.perf_counter()

    accuracy = accuracy_score(
        y_true,
        y_pred
    )

    precision = precision_score(
        y_true,
        y_pred,
        average="weighted",
        zero_division=0
    )

    recall = recall_score(
        y_true,
        y_pred,
        average="weighted",
        zero_division=0
    )

    response_time = (
        end_time - start_time
    ) / len(test_cases)

    print("\n" + "="*60)
    print("MODEL EVALUATION RESULTS")
    print("="*60)

    print(
        f"\nAccuracy      : {accuracy:.4f}"
    )

    print(
        f"Precision     : {precision:.4f}"
    )

    print(
        f"Recall        : {recall:.4f}"
    )

    print(
        f"Response Time : {response_time:.6f} sec/query"
    )

    print("\nClassification Report")

    print(
        classification_report(
            y_true,
            y_pred,
            zero_division=0
        )
    )


if __name__ == "__main__":

    evaluate_model()