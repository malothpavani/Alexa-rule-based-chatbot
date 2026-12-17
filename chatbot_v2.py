
def greet_user():
    bot_name = "Alexa"

    print("Welcome to", bot_name, "Chatbot!")

    user_name = input("What is your name? ").strip()

    print("Hello", user_name, "!")
    print("I am", bot_name, "your personal chatbot.")
    print("Let's start chatting!")


def get_response(question):

    responses = {
        "what is your name": "My name is Alexa!",
        "how old are you": "I am just a chatbot!",
        "what is ai": "AI stands for Artificial Intelligence.",
        "what is python": "Python is a programming language.",
        "what is llm": "LLM stands for Large Language Model.",
        "what is machine learning": "Machine Learning is a branch of AI.",
        "what is deep learning": "Deep Learning uses neural networks.",
        "who created you": "I was created by Pavani!",
        "how are you": "I am doing great! Thanks for asking."
    }

    if question in responses:
        return responses[question]

    else:
        return "Sorry! I don't know that yet."


def show_history(history):

    print("\nConversation History:")

    for message in history:
        print(message)


def chat():

    history = []
    question_count = 0

    while True:

        question = input("You: ").strip().lower()

        if question == "":
            print("Alexa: Please enter something!")
            continue

        if question == "bye":
            print("\nAlexa: Goodbye!")
            print("You asked", question_count, "questions today.")

            show_history(history)

            break

        answer = get_response(question)

        question_count += 1

        history.append("You: " + question)
        history.append("Alexa: " + answer)

        print("Alexa:", answer)
        print("Question number:", question_count)


greet_user()
chat()
