# Improved Rule-Based Chatbot using functions

def get_reply(message):
    message = message.lower()

    if "hello" in message or "hi" in message:
        return "Hello! Nice to meet you."

    elif "how are you" in message:
        return "I'm doing great! Thanks for asking."

    elif "what is your name" in message:
        return "I'm a simple Python chatbot!"

    elif "bye" in message:
        return "Goodbye! Have a nice day."

    else:
        return "I don't understand that, but I'm learning!"

print("Chatbot: Hey there! You can talk to me. (type 'bye' to exit)")

while True:
    user_input = input("You: ")

    reply = get_reply(user_input)
    print("Chatbot:", reply)

    if "bye" in user_input.lower():
        break