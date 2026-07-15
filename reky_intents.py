# ---------- Intent Vocabulary ----------

greetings = [
    "hi",
    "hello",
    "hey",
    "good morning",
    "good afternoon",
    "good evening"
]

identity = [
    "who are you",
    "what are you",
    "tell me about yourself"
]

goodbye = [
    "bye",
    "goodbye",
    "exit",
    "see you"
]


# ---------- Intent Detector ----------

def detect_intents(message):

    found_intents = []

    words = message.split()

    # Identity
    for phrase in identity:
        if phrase in message:
            found_intents.append("identity")
            break

    # Greeting
    for greeting in greetings:

        if " " in greeting:
            if greeting in message:
                found_intents.append("greeting")
                break

        else:
            if greeting in words:
                found_intents.append("greeting")
                break

    # Goodbye
    for phrase in goodbye:

        if " " in phrase:
            if phrase in message:
                found_intents.append("goodbye")
                break

        else:
            if phrase in words:
                found_intents.append("goodbye")
                break

    if len(found_intents) == 0:
        found_intents.append("unknown")

    return found_intents