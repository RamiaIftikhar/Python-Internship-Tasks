# Basic Rule-Based Chatbot

def chatbot_response(user_input):
    # convert input to lowercase (for easy matching)
    user_input = user_input.lower()

    # if-elif logic (required concept)
    if user_input == "hello":
        return "Hi!"
    elif user_input == "how are you":
        return "I'm fine, thanks!"
    elif user_input == "bye":
        return "Goodbye!"
    elif user_input == "what is your name":
        return "I am a simple chatbot."
    else:
        return "Sorry, I don't understand that."


def start_chat():
    print(" Chatbot is ready! Type 'bye' to exit.\n")

    # loop (required concept)
    while True:
        user_input = input("You: ")

        response = chatbot_response(user_input)
        print("Bot:", response)

        # exit condition
        if user_input.lower() == "bye":
            break


# run chatbot
if __name__ == "__main__":
    start_chat()