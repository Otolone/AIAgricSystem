import os
import shutil

SOURCE_DIR = "dataset/tomato_full"
TARGET_DIR = "dataset/tomato_small"

IMAGES_PER_CLASS = 50

os.makedirs(TARGET_DIR, exist_ok=True)

for class_name in os.listdir(SOURCE_DIR):

    source_class = os.path.join(
        SOURCE_DIR,
        class_name
    )

    target_class = os.path.join(
        TARGET_DIR,
        class_name
    )

    os.makedirs(
        target_class,
        exist_ok=True
    )

    images = sorted(
        os.listdir(source_class)
    )[:IMAGES_PER_CLASS]

    for image in images:

        shutil.copy(
            os.path.join(
                source_class,
                image
            ),
            os.path.join(
                target_class,
                image
            )
        )

print("Small dataset created.")