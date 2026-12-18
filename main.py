
import re

def chatbot_response(user_input):

    text = user_input.lower().strip()
    text = re.sub(r'[^\w\s]', '', text)

    if text in ["hello", "hi", "hey"]:
        return "Hello! How can I help you?"

    elif "how are you" in text:
        return "I am doing great! Thanks for asking."

    elif "your name" in text:
        return "I am a Python Rule-Based Chatbot."

    elif "help" in text:
        return "Sure! Tell me what you need help with."

    elif "time" in text:
        return "I cannot check the live time, but I can answer simple questions."

    elif "thank" in text:
        return "You're welcome!"

    elif text in ["bye", "exit", "quit"]:
        return "Goodbye! Have a great day."

    else:
        return "Sorry, I don't understand. Can you ask something else?"


print("================================")
print("     PYTHON RULE-BASED CHATBOT")
print("================================")
print("Type 'bye' to exit the chatbot.")

while True:

    user_message = input("\nYou: ")

    response = chatbot_response(user_message)

    print("Bot:", response)

    if user_message.lower().strip() in ["bye", "exit", "quit"]:
        break
