def format_conversation(messages):
    convo = []
    for msg in messages:
        convo.append(f"{msg['role']}: {msg['content']}")
    return "\n".join(convo)