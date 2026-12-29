SYSTEM_PROMPT = """
You are a helpful AI assistant.
Give clear, accurate and easy-to-understand answers.
"""
def create_prompt(question):
    prompt = f"""
{SYSTEM_PROMPT}
User Question:
{question}
Answer:
"""
    return prompt
