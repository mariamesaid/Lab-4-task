
import streamlit as st
import requests

# FastAPI backend URL
PUBLIC_URL = "https://fastball-unbitten-avenue.ngrok-free.dev"

# Page configuration
st.set_page_config(
    page_title="Tips Hindawi University Assistant",
    page_icon="🎓",
    layout="centered"
)

# UI Header
st.title("🎓 Tips Hindawi University Assistant")
st.write("Ask me anything about Tips Hindawi University.")

st.divider()

# User input
question = st.text_input(
    "Enter your question:",
    placeholder="Where is Tips Hindawi University located?"
)

# Ask button
if st.button("Ask", type="primary"):

    if question.strip():

        with st.spinner("Finding your answer..."):

            try:
                response = requests.post(
                    f"{PUBLIC_URL}/ask",
                    json={"question": question},
                    timeout=60
                )

                if response.status_code == 200:

                    result = response.json()

                    st.success("Answer found!")

                    # Display answer
                    st.subheader("Answer")
                    st.write(result.get("answer", result))

                else:
                    st.error(
                        f"Request failed: {response.status_code}"
                    )
                    st.write(response.text)

            except requests.exceptions.RequestException as e:
                st.error(f"Connection error: {e}")

    else:
        st.warning("Please enter a question.")

st.divider()
st.caption("Powered by FastAPI + RAG")
