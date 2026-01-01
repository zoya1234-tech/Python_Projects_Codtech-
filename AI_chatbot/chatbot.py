import nltk
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer

lemmatizer = WordNetLemmatizer()

# Simple predefined responses
responses = {
    "hello": "Hello! How can I help you?",
    "hi": "Hi there! What can I do for you?",
    "how are you": "I'm doing great! Thanks for asking.",
    "your name": "I am a simple AI chatbot built using Python and NLP.",
    "bye": "Goodbye! Have a nice day.",
    "help": "I can answer simple questions. Try asking about my name or say hello."
}

def preprocess(text):
    tokens = word_tokenize(text.lower())
    lemmas = [lemmatizer.lemmatize(token) for token in tokens]
    return " ".join(lemmas)

def chatbot_response(user_input):
    processed_input = preprocess(user_input)

    for key in responses:
        if key in processed_input:
            return responses[key]

    return "Sorry, I didn't understand that. Can you rephrase?"

print("🤖 Chatbot is running (type 'by' to exit)\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "by":
        print("Bot:", responses["by"])
        break

    response = chatbot_response(user_input)
    print("Bot:", response)
