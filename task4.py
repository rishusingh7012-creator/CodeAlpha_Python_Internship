def chatbot():

    print("Chatbot: Hello! I am a simple chatbot.")
    print("Chatbot: Type 'bye' to exit.\n")

    while True:

        user = input("You: ").lower().strip()

        if user == "hello":
            print("Chatbot: Hi!")

        elif user == "hi":
            print("Chatbot: Hello! How can I help you?")

        elif user == "how are you":
            print("Chatbot: I'm fine, thanks!")

        elif user == "what is your name":
            print("Chatbot: My name is SimpleBot.")

        elif user == "thank you":
            print("Chatbot: You're welcome!")

        elif user == "bye":
            print("Chatbot: Goodbye!")
            break

        else:
            print("Chatbot: Sorry, I don't understand.")


if __name__ == "__main__":
    chatbot()