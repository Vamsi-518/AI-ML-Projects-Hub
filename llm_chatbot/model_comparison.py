
from mistral_model import mistral_response
from llama2_model import llama2_response


def compare_models(question):
    if not isinstance(question, str) or not question.strip():
        return {
            "Mistral": "Please enter a question.",
            "Llama 2": "Please enter a question."
        }
    results = {}
    try:
        results["Mistral"] = mistral_response(question)
    except Exception as error:
        results["Mistral"] = f"Mistral Error: {error}"
    try:
        results["Llama 2"] = llama2_response(question)
    except Exception as error:
        results["Llama 2"] = f"Llama 2 Error: {error}"
    return results
