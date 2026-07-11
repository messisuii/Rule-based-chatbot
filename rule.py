def chatbot_response(user_input):
    user_input = user_input.lower().strip()

    # Dictionary of keywords mapped to responses
    responses = {
        "hello": "Hi there! How can I help you today?",
        "hi": "Hello! What's on your mind?",
        "how are you": "I'm just a program, but I'm doing great! How about you?",
        "your name": "I'm a simple rule-based chatbot.",
        "help": "I can chat about basic things. Try saying 'hello', 'bye', or ask my name!",
        "bye": "Goodbye! Have a great day!",
        "thanks": "You're welcome!",
        "thank you": "No problem, happy to help!",
    }

    # Check if any keyword is in the user's input
    for keyword, response in responses.items():
        if keyword in user_input:
            return response

    # Default response if no keyword matches
    return "I'm not sure how to respond to that. Could you rephrase?"


def run_chatbot():
    print("Chatbot: Hi! Type 'bye' to exit.")
    while True:
        user_input = input("You: ")  

        if user_input.strip() == "":
            print("Chatbot: Please type something!")
            continue

        if user_input.lower().strip() == "bye":
            print("Chatbot:", chatbot_response(user_input))
            break

        response = chatbot_response(user_input)
        print("Chatbot:", response)


if __name__ == "__main__":
    run_chatbot()