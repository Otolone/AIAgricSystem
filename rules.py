# rules.py
# Knowledge Base for Tomato Disease Diagnosis Expert System

rules = [

    {
        "symptoms": [
            "small_dark_spots",
            "yellow_halo",
            "leaf_drop"
        ],
        "disease": "Bacterial Spot"
    },

    {
        "symptoms": [
            "yellow_leaves",
            "brown_spots",
            "concentric_rings"
        ],
        "disease": "Early Blight"
    },

    {
        "symptoms": [
            "dark_lesions",
            "water_soaked_lesions",
            "high_humidity"
        ],
        "disease": "Late Blight"
    },

    {
        "symptoms": [
            "yellow_spots",
            "olive_green_mold"
        ],
        "disease": "Leaf Mold"
    },

    {
        "symptoms": [
            "gray_center_spots",
            "dark_margins",
            "yellowing_leaves"
        ],
        "disease": "Septoria Leaf Spot"
    },

    {
        "symptoms": [
            "yellow_speckles",
            "leaf_webbing",
            "dry_leaves"
        ],
        "disease": "Spider Mites"
    },

    {
        "symptoms": [
            "circular_brown_lesions",
            "concentric_rings",
            "defoliation"
        ],
        "disease": "Target Spot"
    },

    {
        "symptoms": [
            "mottled_leaves",
            "leaf_distortion",
            "stunted_growth"
        ],
        "disease": "Tomato Mosaic Virus"
    },

    {
        "symptoms": [
            "leaf_curling",
            "yellow_leaves",
            "stunted_growth"
        ],
        "disease": "Tomato Yellow Leaf Curl Virus"
    },

    {
        "symptoms": [
            "green_leaves",
            "no_spots",
            "normal_growth"
        ],
        "disease": "Healthy Tomato Plant"
    }
]