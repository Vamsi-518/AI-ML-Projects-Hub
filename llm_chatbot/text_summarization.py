from mistral_model import mistral_response
def summarize_text(text):
    if not text.strip():
        return "Please enter some text to summarize."
    prompt = f"""
You are an expert text summarizer.
Summarize the following text.
Keep the important information.
Use simple and clear language.
Text:
{text}
Summary:
"""
    return mistral_response(prompt)
