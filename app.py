import streamlit as st
from transformers import pipeline

# Load summarization model
@st.cache_resource
def load_model():
    return pipeline("summarization", model="Falconsai/text_summarization")

summarizer = load_model()

# Streamlit UI
st.set_page_config(page_title="Text Summarizer", page_icon="", layout="wide")

st.title("Text Summarizer")
st.write("Paste any text below and get a concise summary.")

# User input
text_input = st.text_area("Enter your text here:", height=200)

# Controls
col1, col2 = st.columns(2)
with col1:
    min_length = st.slider("Minimum Summary Length", 30, 150, 50)
with col2:
    max_length = st.slider("Maximum Summary Length", 50, 400, 150)

# Summarize button
if st.button("Summarize"):
    if text_input.strip():
        with st.spinner("Summarizing..."):
            summary = summarizer(
                text_input,
                max_length=max_length,
                min_length=min_length,
                do_sample=False
            )
            st.subheader("Summary")
            st.success(summary[0]['summary_text'])
    else:
        st.warning(" Please enter some text first.")