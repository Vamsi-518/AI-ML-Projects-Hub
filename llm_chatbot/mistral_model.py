import ollama


def mistral_response(prompt):
    try:
        response = ollama.chat(
            model="mistral",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )
        return response.message.content
    except Exception as error:
        return f"Mistral Error: {error}"