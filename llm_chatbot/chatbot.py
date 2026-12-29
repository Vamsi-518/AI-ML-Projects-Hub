from mistral_model import mistral_response
from llama2_model import llama2_response
from prompt_templates import create_prompt


def chatbot(question, model):
    if not isinstance(question, str) or not question.strip():
        return "Please enter a question."

    prompt = create_prompt(question)

    if model == "Mistral":
        return mistral_response(prompt)
    if model == "Llama 2":
        return llama2_response(prompt)
    return "Please select a valid model."
