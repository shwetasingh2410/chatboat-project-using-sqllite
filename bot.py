def get_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input:
        return "Hi! Nice to meet you."

    elif "your name" in user_input:
        return "I am a Python chatbot."

    elif "how are you" in user_input:
        return "I am doing great!"

    elif "help" in user_input:
        return "I can answer simple questions like greeting, name, or exit."

    elif "bye" in user_input:
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I didn't understand that."
