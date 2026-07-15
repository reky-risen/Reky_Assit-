import string
import reky_intents
import reky_responses

while True:

    # Get the user's message
    message = input("You: ").lower().strip()

    # Remove punctuation
    message = message.translate(
        str.maketrans("", "", string.punctuation)
    )

    # Ask the detective what intents were found
    intents = reky_intents.detect_intents(message)

    # Handle every detected intent
    for intent in intents:

        if intent == "greeting":
            print("Reky:", reky_responses.greeting())

        elif intent == "identity":
            print("Reky:", reky_responses.identity())

        elif intent == "goodbye":
            print("Reky:", reky_responses.goodbye())
            break

        elif intent == "unknown":
            print("Reky:", reky_responses.unknown())

    # If goodbye was one of the intents, end the chatbot
    if "goodbye" in intents:
        break