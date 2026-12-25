import streamlit as st

st.title("AI Text Summarizer")
st.write("Paste long text, get short summary!")

text = st.text_area("Paste your long paragraph here")

if st.button("Summarize"):
    if text:
        # Simple logic - first 2 sentences as summary
        sentences = text.split(".")
        summary = ". ".join(sentences[:2]) + "."
        st.subheader("Summary:")
        st.success(summary)
        st.write("Original Length:", len(text), "characters")
        st.write("Summary Length:", len(summary), "characters")
    else:
        st.warning("Please paste some text first!")