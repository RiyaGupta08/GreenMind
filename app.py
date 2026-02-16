import streamlit as st
import requests

#page setup
st.set_page_config(
    page_title="GreenMind 🌱",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 GreenMind – Local GenAI Sustainability Assistant")
st.write("A local GenAI application using LLaMA 3 via Ollama.")

st.divider()

#user input
question = st.text_area(
    "Enter your sustainability-related question:",
    placeholder="Is switching from plastic bottles to steel better for students?"
)

user_type = st.selectbox(
    "Who are you?",
    ["Student", "Household", "Organization"]
)

#analyze button
if st.button("Analyze 🌱"):

    if len(question.strip().split()) < 4:
        st.warning("Please enter a clear sustainability-related question.")
        st.stop()

    with st.spinner("Analyzing with local GenAI..."):

        prompt = f"""
You are a sustainability expert.

User type: {user_type}

Analyze the decision below and respond in this format:

Impact:
Alternatives:
Actions:
Long-Term Benefit:

Decision:
{question}
"""

        try:
            response = requests.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": "llama3",
                    "prompt": prompt,
                    "stream": False,
                    "options": {
                        "num_predict": 300
                    }
                },
                timeout=180
            )

            if response.status_code != 200:
                st.error("Ollama returned an error")
                st.code(response.text)
                st.stop()

            data = response.json()
            output = data.get("response", "").strip()

            if output:
                st.success("Analysis Complete 🌿")
                st.markdown(output)
            else:
                st.warning("Model responded but returned no text.")
                st.code(data)

        except requests.exceptions.ConnectionError:
            st.error("Could not connect to the local LLM. Make sure Ollama is running.")

        except Exception as e:
            st.error("Unexpected error occurred.")
            st.code(e)

st.divider()
st.caption("Powered by LLaMA 3 (Local via Ollama) + Streamlit")