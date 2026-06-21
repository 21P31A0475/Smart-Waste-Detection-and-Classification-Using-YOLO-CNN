import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

model = tf.keras.models.load_model('mobilenet_smart_waste_detection.h5')

class_names = [
    'cardboard',
    'glass',
    'metal',
    'paper',
    'plastic',
    'trash'
]

st.title("Smart Waste Classification System")

st.image(r"https://cd20a614c9.clvaw-cdnwnd.com/947f78598f8bbecad03916d6f074aaec/200000184-d8027d802a/shutterstock.jpg?ph=cd20a614c9", use_container_width=True)

uploaded_file = st.file_uploader(
    "Upload a Waste Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.image(image, caption="Uploaded Image", width=250)

    img = image.resize((160, 160))
    img = np.array(img)

    img = img.astype("float32") / 255.0
    img = np.expand_dims(img, axis=0)

    pred = model.predict(img)

    class_index = np.argmax(pred)
    confidence = np.max(pred)

    st.success(
        f"Predicted Class: {class_names[class_index].title()}"
    )

    st.write(
        f"Confidence: {confidence*100:.2f}%"
    )