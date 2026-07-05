import streamlit as st
from gemini_analyzer import analyze_concept

st.set_page_config(page_title="Voice Based Concept Understanding Analyser")

st.title("🎤 Voice Based Concept Understanding Analyser")

api_key = st.text_input("Enter your Gemini API Key", type="password")

topic = st.text_input("Enter the Topic")

explanation = st.text_area("Explain the topic in your own words")

if st.button("Analyze"):
    if api_key and topic and explanation:
        with st.spinner("Analyzing..."):
            result = analyze_concept(topic, explanation, api_key)

        st.subheader("AI Feedback")
        st.write(result)
    else:
        st.warning("Please fill in all fields.")