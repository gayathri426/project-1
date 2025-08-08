from  transformers import pipeline
import streamlit as st
#Load sentiments model
@st.cache_resource
def load_model():
    return pipeline("sentiment-analysis")

analyzer = load_model()
#App Title
st.title("Sentiment Analysis App")
st.subheader("Check how happy or sad your sentence is!")
#Text input
user_input = st.text_area("Enter your sentence:")

#Analyze button
if st.button("ANalyze Sentiment"):
    if user_input:
        result=analyzer(user_input)[0]
        st.write("**Sentiment",result["label"])
        st.write("**Confidence:**",round(result["score"]*10))
    else:
        st.warning("Please enter a sentence.")