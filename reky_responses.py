import random

def greeting():
    replies = [
        "Hello!",
        "Hey!",
        "Hi there!",
        "yo!!"
    ]
    return random.choice(replies)


def identity():
    replies = [
        "I am Reky.",
        "I'm Reky, your assistant."
    ]
    return random.choice(replies)


def unknown():
    replies = [
        "I don't understand yet.",
        "Could you rephrase that?"
    ]
    return random.choice(replies)

def goodbye():
    replies = [
        "Goodbye!",
        "See you later!",
        "Bye!"
    ]
    return random.choice(replies)