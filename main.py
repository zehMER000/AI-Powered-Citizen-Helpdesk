import streamlit as st
from ollama_service import (
    generate_response,
    generate_stream
)

st.set_page_config(
    page_title="Citizen AI Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Smart Citizen AI Assistant")
st.write(
    "Konish's local AI assistant powered by "
    "Python, Ollama and Gemma 4."
)

# Sidebar settings
st.sidebar.header("LLM Configuration")
temperature = st.sidebar.slider(
    "Temperature",
    min_value=0.0,
    max_value=2.0,
    value=1.0,
    step=0.1
)
top_p = st.sidebar.slider(
    "Top P",
    min_value=0.1,
    max_value=1.0,
    value=0.95,
    step=0.05
)
top_k = st.sidebar.slider(
    "Top K",
    min_value=1,
    max_value=100,
    value=64
)
num_predict = st.sidebar.number_input(
    "Maximum Output Tokens",
    min_value=50,
    max_value=2000,
    value=500
)
num_ctx = st.sidebar.selectbox(
    "Context Window",
    options=[2048, 4096, 8192, 16384],
    index=1
)
streaming = st.sidebar.checkbox(
    "Enable Streaming",
    value=True
)

# Category selection
st.subheader("Select Your Requirement")
category = st.selectbox(
    "Choose a service",
    [
        "Complaint Writing",
        "Electricity Bill Explanation",
        "Water Bill Explanation",
        "Formal Application Writing",
        "Banking Terminology"
        "Daily Life Assistance"
    ]
)

# User input
question = st.text_area(
    "Describe your problem",
    placeholder="Example: My electricity bill is unusually high..."
)

# Session history
if "history" not in st.session_state:
    st.session_state.history = []

# Generate button
if st.button("Generate AI Response"):
    if not question.strip():
        st.warning("Please enter your question.")
    else:
        try:
            with st.spinner("Connecting to Gemma 4..."):
                if streaming:
                    answer = st.write_stream(
                        generate_stream(
                            category,
                            question,
                            temperature,
                            top_p,
                            top_k,
                            num_predict,
                            num_ctx
                        )
                    )
                else:
                    answer = generate_response(
                        category,
                        question,
                        temperature,
                        top_p,
                        top_k,
                        num_predict,
                        num_ctx
                    )
                    st.markdown(answer)

                st.session_state.history.append(
                    {
                        "category": category,
                        "question": question,
                        "answer": answer
                    }
                )
        except Exception as e:
            st.error(
                "Unable to connect to Ollama. "
                "Check whether Ollama is running "
                "and Gemma 4 is installed."
            )
            st.caption(str(e))

# Display previous history
st.divider()
st.subheader("Previous Conversations")
for item in reversed(st.session_state.history):
    with st.expander(item["question"]):
        st.caption(item["category"])
        st.markdown(item["answer"])

if st.button("Clear Conversation History"):
    st.session_state.history = []
    st.rerun()

st.divider()
st.caption(
    "Developed by Konish Chakraborty using Ollama and Gemma 4"
    "Runs locally"
)
