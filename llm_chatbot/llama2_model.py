import ollama


def llama2_response(prompt):
    try:
        response = ollama.chat(
            model="llama2",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )
        return response.message.content
    except Exception as error:
        return f"Llama 2 Error: {error}"