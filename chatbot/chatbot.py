
bot_name = "Alexa"

print("Welcome to", bot_name, "Chatbot!")

user_name = input("What is your name? ")

print("Hello", user_name, "!")
print("I am", bot_name, "your personal chatbot.")
print("Let's start chatting!")


responses = {
    "what is your name": "My name is Alexa!",
    "how old are you": "I am just a chatbot!",
    "what is ai": "AI stands for Artificial Intelligence.",
    "what is python": "Python is a programming language.",
    "who created you": "I was created by my developer!",
    "how are you": "I am doing great! How are you?",
    "what is machine learning": "Machine learning is a branch of AI.",
    "what is llm": "LLM stands for Large Language Model.",
    "what is chatgpt": "ChatGPT is an AI chatbot developed by OpenAI.",
    "what is your purpose": "I am here to chat and answer your questions!"
}

history = []
message_count = 0


fallback_responses = [
    "Interesting question! I don't know that yet.",
    "I am still learning. Can you ask something else?",
    "Sorry! I haven't learned that topic yet."
]

fallback_count = 0


while True:
    question = input("You: ").strip().lower()

    if question != "bye":
        message_count = message_count + 1

    if question == "bye":
        print("Alexa: Goodbye!")
        print("you asked me", message_count, "questions.")

        for item in history:
            print(item)
        break

    history.append(question)

    if question in responses:
        print("Alexa:", responses[question])
    else:
        print("Alexa:", fallback_responses[fallback_count])

    fallback_count = fallback_count + 1

    if fallback_count == 3:
        fallback_count = 0
