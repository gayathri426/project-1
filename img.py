import streamlit as st
import tensorflow as tf
from PIL import Image
import numpy as np
st.title("🌄Image Classifier App")
st.subheader("Upload an image and let AI predict what it is!")

#upload image
uploaded_file = st.file_uploader("Choose an image...",type=["jpg","jpeg","png"])
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image,caption='Uploaded Image.',use_column_width=True)
    st.write("")
    #load pre-traained model(MobileNetV2)
    model = tf.keras.applications.MobileNetV2(weights='imagenet')
    st.text("Classifying..")
    #Preprocess image
    img = image.resize((224,224))
    img_array = tf.keras.preprocessing.image.img_to_array(img)
    img_array = np.expand_dims(img_array,axis=0)
    img_array = tf.keras.applications.mobilenet_v2.preprocess_input(img_array)
     #predict
    predictions = model.predict(img_array)
    decoded = tf.keras.applications.mobilenet_v2.decode_predictions(predictions,top=3)[0]
    st.write("### Top Predictions:")
    for label_id, label,confidence in decoded:
        st.write(f"**{label}**: {confidence*100:.2f}%")