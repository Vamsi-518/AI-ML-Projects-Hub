from streamlit.testing.v1 import AppTest

from chatbot import chatbot
from model_comparison import compare_models


def test_empty_chat_question():
    assert chatbot("   ", "Mistral") == "Please enter a question."


def test_empty_comparison_question():
    assert compare_models("") == {
        "Mistral": "Please enter a question.",
        "Llama 2": "Please enter a question.",
    }


def test_app_loads_with_chat_feature():
    at = AppTest.from_file("app.py").run()
    assert not at.exception
    assert at.title
    assert at.chat_input


def test_summarization_requires_text():
    at = AppTest.from_file("app.py").run()
    at.segmented_control(key="selected_feature").set_value("Summarize").run()
    at.button(key="summarize_button").click().run()

    assert at.warning
    assert not at.exception


def test_model_comparison_handles_empty_question():
    at = AppTest.from_file("app.py").run()
    at.segmented_control(key="selected_feature").set_value("Compare").run()
    at.button(key="compare_button").click().run()

    assert at.warning
    assert not at.exception
