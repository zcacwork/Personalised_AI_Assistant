def route_input(user_input):
    text = user_input.lower()

    if "remind" in text or "task" in text:
        return "task"
    elif "study" in text or "exam" in text:
        return "study"
    elif "open" in text:
        return "command"
    else:
        return "chat"