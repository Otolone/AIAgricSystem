import numpy as np
import tensorflow as tf

from PIL import Image

MODEL_PATH = "vision/tomato_leaf_cnn.h5"

model = tf.keras.models.load_model(
    MODEL_PATH
)

CLASS_NAMES = [

    "Bacterial Spot",

    "Early Blight",

    "Late Blight",

    "Leaf Mold",

    "Septoria Leaf Spot",

    "Spider Mites",

    "Target Spot",

    "Tomato Mosaic Virus",

    "Tomato Yellow Leaf Curl Virus",

    "Healthy Tomato Plant"
]


def predict_image(image_path):

    image = Image.open(
        image_path
    )

    image = image.convert("RGB")

    image = image.resize(
        (224, 224)
    )

    image = np.array(image)

    image = np.expand_dims(
        image,
        axis=0
    )

    prediction = model.predict(
        image,
        verbose=0
    )

    index = np.argmax(prediction)

    confidence = (
        np.max(prediction)
        * 100
    )

    disease = CLASS_NAMES[index]

    return disease, round(confidence, 2)