# LLM Chatbot: End-to-End Overview

The project is a local AI chatbot built with Python, Streamlit, and Ollama. It supports chat, text summarization, and Mistral-versus-Llama 2 comparison.

Entry point: `app.py`

## Architecture

```text
User
  |
  v
Streamlit UI
  |
  |-- Chat -> chatbot.py -> prompt_templates.py
  |                         |
  |                         v
  |                 mistral_model.py / llama2_model.py
  |
  |-- Summarize -> text_summarization.py -> mistral_model.py
  |
  |-- Compare -> model_comparison.py -> mistral_model.py
                                       -> llama2_model.py
                                              |
                                              v
                                         Ollama API
                                              |
                                              v
                                      Mistral / Llama 2
```

All model requests run on the local machine. No external LLM API or API key is required.

## Components

| Component | Responsibility |
|---|---|
| `app.py` | Streamlit interface, sidebar controls, chat state, and feature navigation |
| `chatbot.py` | Selects Mistral or Llama 2 and processes chat prompts |
| `prompt_templates.py` | Wraps the user question in a system prompt |
| `mistral_model.py` | Sends prompts to the local Mistral model |
| `llama2_model.py` | Sends prompts to the local Llama 2 model |
| `text_summarization.py` | Constructs a summarization prompt and calls Mistral |
| `model_comparison.py` | Runs the same question against both models |
| `chat_history.py` | Stores and clears conversation history in Streamlit session state |
| `requirements.txt` | Declares Streamlit and Ollama dependencies |

## End-to-End Chat Flow

1. The user opens the Streamlit application.
2. Streamlit initializes `st.session_state.history`.
3. The user selects Mistral or Llama 2 from the sidebar.
4. The user enters a message in `st.chat_input`.
5. The message is added to session history.
6. `chatbot.py` validates the model and creates a prompt.
7. The prompt is sent to Ollama using `ollama.chat`.
8. Ollama runs the selected model locally.
9. The response text is returned to Streamlit.
10. The assistant response is displayed and appended to history.

Conceptually:

```python
prompt = create_prompt(question)
response = ollama.chat(
    model="mistral",
    messages=[{"role": "user", "content": prompt}],
)
return response.message.content
```

## Summarization Flow

1. The user selects “Summarize”.
2. Text is entered into `st.text_area`.
3. `summarize_text()` creates a summarization prompt.
4. The prompt is sent to Mistral.
5. Mistral returns a concise summary.
6. The summary is rendered in the UI.

## Comparison Flow

1. The user selects “Compare”.
2. One question is submitted.
3. `compare_models()` sends the question to both models.
4. Mistral and Llama 2 execute independently.
5. The responses are displayed side by side.

## State and Session Management

Conversation messages are stored in Streamlit session state:

```python
st.session_state.history = []
```

Each message contains:

```python
{
    "role": "user",
    "content": "What is an LLM?"
}
```

or:

```python
{
    "role": "assistant",
    "content": "An LLM is..."
}
```

Session state preserves chat history during reruns but not across browser sessions.

# Interview Questions

## 1. What is the purpose of each component?

**Answer:** Streamlit provides the UI and session state. Ollama provides a local runtime for model inference. The model modules communicate with Ollama, while the feature modules coordinate prompts and outputs.

## 2. How does the application handle chat history?

**Answer:** It stores message dictionaries in `st.session_state.history`. When the user submits a question, the application appends the user message, generates the response, and appends the assistant message.

## 3. Why use Ollama instead of an external API?

**Answer:** Ollama allows the application to run models locally without external API keys or network calls. This improves privacy and removes usage charges, but the machine must provide enough RAM and CPU or GPU capacity.

## 4. What is the role of the prompt template?

**Answer:** It separates system instructions from user input and gives the model a consistent response format. It is also the natural place to add persona instructions, context, and few-shot examples.

## 5. What happens if a model or Ollama service is unavailable?

**Answer:** The model modules catch exceptions and return errors beginning with `Mistral Error:` or `Llama 2 Error:`. This keeps the application usable but could be improved with explicit UI alerts and connection detection.

## 6. How would you reduce response latency?

**Suggested improvements:**

- Use streaming responses instead of waiting for the complete result
- Validate model availability at startup
- Cache model clients or resource setup
- Keep Ollama on a machine with adequate GPU memory
- Move expensive operations out of UI reruns
- Add request timeouts

## 7. How is model comparison implemented?

**Answer:** `compare_models()` calls `mistral_response()` and `llama2_response()` with the same question and returns a dictionary containing each model’s output.

## 8. How would you improve this application for production?

**Answer:**

- Add persistent database-backed conversation storage
- Add authentication
- Add streaming responses
- Add structured logging and request tracing
- Add model health checks
- Implement conversation limits
- Add content filtering and prompt-injection protections
- Add automated tests
- Support configurable model names and Ollama hosts
- Add retry and timeout policies
- Containerize with Docker
- Add monitoring for latency and failure rates

## 9. What is the difference between Mistral and Llama 2?

**Answer:** Both are open-weights LLM families, but exact behavior depends on model size and version. Mistral is often chosen for fast instruction-following, while Llama 2 is a general-purpose Meta model. The correct choice should be validated through task-specific benchmarks rather than assumptions.

## 10. How would you evaluate response quality?

**Answer:** Use offline datasets covering factual accuracy, summarization quality, instruction adherence, response latency, hallucination rate, toxicity, and context retention. The project could expose per-response feedback and store ratings for comparison.

# Strengths

- Simple, understandable separation of features
- Local execution through Ollama
- Streamlit session-state chat history
- Multiple model workflows
- Small codebase suitable for learning and demonstrations
- No external API-key dependency

# Potential Weaknesses

- Conversation history is not persistent
- Messages are not stored across browser sessions
- Ollama availability is not checked at startup
- No streaming output
- Model calls block the UI during generation
- Errors are returned as text instead of structured exceptions
- There is no logging or observability
- Chat history is not currently sent back to Ollama as conversation context
- Model comparison executes sequentially and may take longer than necessary

# Recommended Architecture for a Production Version

```text
Browser
  |
  v
Streamlit or React UI
  |
  v
FastAPI Backend
  |
  |-- Authentication
  |-- Prompt validation
  |-- Rate limiting
  |-- Model routing
  |-- Conversation management
  |
  v
Ollama / Model Gateway
  |
  v
Mistral / Llama 2 / Future Models
```

A production backend could also use PostgreSQL for conversation history and Redis for caching or short-lived sessions.

# Setup and Running

```powershell
cd D:\llm_chatbot\llm_chatbot
ollama pull mistral
ollama pull llama2
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py

Open the application locally at [http://localhost:8501](http://localhost:8501).

