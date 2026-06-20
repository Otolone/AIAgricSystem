# gui/main_window.py

import dearpygui.dearpygui as dpg

from hybrid.image_expert_system import (
    diagnose_from_image
)

from hybrid.hybrid_diagnosis import (
    hybrid_diagnose
)

from knowledge_base.rules import RULES

from database.save_consultation import (
    save_consultation
)

from database.history import (
    get_consultation_history
)


# =====================================================
# Build master symptom list
# =====================================================

ALL_SYMPTOMS = sorted(
    {
        symptom
        for rule in RULES
        for symptom in rule["symptoms"]
    }
)


# =====================================================
# Image Diagnosis
# =====================================================

def image_selected(sender, app_data):

    file_path = app_data["file_path_name"]

    dpg.set_value(
        "selected_image",
        file_path
    )

    try:

        result = diagnose_from_image(
            file_path
        )

        report = f"""
========================================
IMAGE-BASED DIAGNOSIS
========================================

Image:
{file_path}

Disease:
{result['disease']}

Confidence:
{result['confidence']}%

Description:
{result['description']}

Treatment:
{result['treatment']}
"""

        dpg.set_value(
            "result_text",
            report
        )

    except Exception as e:

        dpg.set_value(
            "result_text",
            f"Image analysis failed:\n\n{str(e)}"
        )


# =====================================================
# Symptom-Based Diagnosis
# =====================================================

def run_diagnosis():

    selected_symptoms = []

    for symptom in ALL_SYMPTOMS:

        if dpg.get_value(symptom):
            selected_symptoms.append(symptom)

    if not selected_symptoms:

        dpg.set_value(
            "result_text",
            "Please select at least one symptom."
        )

        return

    try:

        result = hybrid_diagnose(
            selected_symptoms
        )

        save_consultation(
            result
        )

        report = f"""
========================================
SYMPTOM-BASED DIAGNOSIS
========================================

Disease:
{result['final_diagnosis']}

Confidence:
{result['confidence']}%

Description:
{result['description']}

Treatment:
{result['treatment']}

Rule-Based Result:
{result['rule_based_result']}

AI Prediction:
{result['ai_result']}
"""

        dpg.set_value(
            "result_text",
            report
        )

        load_history()

    except Exception as e:

        dpg.set_value(
            "result_text",
            f"Diagnosis failed:\n\n{str(e)}"
        )


# =====================================================
# Consultation History
# =====================================================

def load_history():

    try:

        history = get_consultation_history()

        text = ""

        for diagnosis, confidence, date in history:

            text += (
                f"{date} | "
                f"{diagnosis} | "
                f"{confidence}%\n"
            )

        dpg.set_value(
            "history_text",
            text
        )

    except Exception as e:

        dpg.set_value(
            "history_text",
            f"Failed to load history:\n{str(e)}"
        )


# =====================================================
# Build GUI
# =====================================================

def build_gui():

    dpg.create_context()

    # -------------------------------------------------
    # Native DearPyGui File Dialog
    # -------------------------------------------------

    with dpg.file_dialog(
        directory_selector=False,
        show=False,
        callback=image_selected,
        tag="image_file_dialog",
        width=900,
        height=600
    ):

        dpg.add_file_extension(
            ".jpg",
            color=(0, 255, 0, 255)
        )

        dpg.add_file_extension(
            ".jpeg",
            color=(0, 255, 0, 255)
        )

        dpg.add_file_extension(
            ".png",
            color=(0, 255, 0, 255)
        )

        dpg.add_file_extension(
            ".bmp",
            color=(0, 255, 0, 255)
        )

        dpg.add_file_extension(".*")

    # -------------------------------------------------
    # Main Window
    # -------------------------------------------------

    with dpg.window(
        label="AI Agricultural Expert System",
        width=1100,
        height=850
    ):

        dpg.add_text(
            "Tomato Disease Expert System"
        )

        dpg.add_separator()

        # =============================================
        # Symptom-Based Diagnosis
        # =============================================

        dpg.add_text(
            "SYMPTOM-BASED DIAGNOSIS"
        )

        dpg.add_text(
            "Select the observed symptoms:"
        )

        for symptom in ALL_SYMPTOMS:

            dpg.add_checkbox(
                label=symptom.replace(
                    "_",
                    " "
                ).title(),
                tag=symptom
            )

        dpg.add_button(
            label="Run Diagnosis",
            callback=run_diagnosis
        )

        dpg.add_separator()

        # =============================================
        # Image-Based Diagnosis
        # =============================================

        dpg.add_text(
            "IMAGE-BASED DIAGNOSIS"
        )

        dpg.add_input_text(
            tag="selected_image",
            readonly=True,
            width=950,
            hint="No image selected"
        )

        dpg.add_button(
            label="Upload Tomato Leaf Image",
            callback=lambda:
                dpg.show_item(
                    "image_file_dialog"
                )
        )

        dpg.add_separator()

        # =============================================
        # Results
        # =============================================

        dpg.add_text(
            "Diagnosis Results"
        )

        dpg.add_input_text(
            tag="result_text",
            multiline=True,
            readonly=True,
            width=950,
            height=250
        )

        dpg.add_separator()

        # =============================================
        # Consultation History
        # =============================================

        dpg.add_text(
            "Consultation History"
        )

        dpg.add_input_text(
            tag="history_text",
            multiline=True,
            readonly=True,
            width=950,
            height=180
        )

    dpg.create_viewport(
        title="AIAgricSystem",
        width=1200,
        height=900
    )

    dpg.setup_dearpygui()

    dpg.show_viewport()

    load_history()

    dpg.start_dearpygui()

    dpg.destroy_context()