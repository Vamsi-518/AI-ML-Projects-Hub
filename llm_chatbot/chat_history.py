def add_message(history, role, content):
    history.append({
        "role": role,
        "content": content
    })
    return history
def clear_history(history):
    history.clear()
    return history
