import streamlit as st
from chatbot import chatbot
from chat_history import add_message, clear_history
from text_summarization import summarize_text
from model_comparison import compare_models

st.set_page_config(
    page_title="Local LLM assistant",
    page_icon=":material/smart_toy:",
    layout="wide"
)

if "history" not in st.session_state:
    st.session_state.history = []

with st.sidebar:
    st.title("Local assistant")
    model = st.selectbox(
        "Model",
        ["Mistral", "Llama 2"],
        key="selected_model"
    )
    menu = st.segmented_control(
        "Feature",
        ["Chat", "Summarize", "Compare"],
        key="selected_feature",
        selection_mode="single",
        default="Chat"
    )
    st.caption("Powered by Ollama running on this machine.")

if menu == "Chat":
    st.title("Chat")
    if st.session_state.history:
        if st.button("Clear chat", icon=":material/delete:", key="clear_chat"):
            clear_history(st.session_state.history)
            st.rerun()

    for message in st.session_state.history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    prompt = st.chat_input(
        "Ask the local model a question",
        submit_mode="disable",
        key="chat_prompt"
    )
    if prompt:
        add_message(st.session_state.history, "user", prompt)
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.status(":shimmer[Generating a response]", type="compact") as status:
                answer = chatbot(prompt, model)
                status.update(
                    label="Response ready",
                    state="complete"
                )
            st.markdown(answer)

        add_message(st.session_state.history, "assistant", answer)

elif menu == "Summarize":
    st.title("Text summarization")
    text = st.text_area(
        "Text to summarize",
        height=220,
        max_chars=10000,
        key="summary_text"
    )
    if st.button(
        "Summarize",
        icon=":material/summarize:",
        type="primary",
        key="summarize_button"
    ):
        if text.strip():
            with st.spinner("Summarizing with Mistral..."):
                summary = summarize_text(text)
            st.subheader("Summary")
            st.markdown(summary)
        else:
            st.warning("Enter some text to summarize.")

elif menu == "Compare":
    st.title("Model comparison")
    question = st.text_input(
        "Question",
        key="comparison_question",
        placeholder="Ask both models the same question"
    )
    if st.button(
        "Compare models",
        icon=":material/compare:",
        type="primary",
        key="compare_button"
    ):
        if question.strip():
            with st.spinner("Waiting for Mistral and Llama 2..."):
                results = compare_models(question)
            mistral_col, llama_col = st.columns(2)
            with mistral_col:
                st.subheader("Mistral")
                st.markdown(results["Mistral"])
            with llama_col:
                st.subheader("Llama 2")
                st.markdown(results["Llama 2"])
        else:
            st.warning("Enter a question to compare.")

