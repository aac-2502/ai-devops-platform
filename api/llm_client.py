import random

def run_llm(prompt: str):

    responses = [
        "DevOps enables faster delivery through automation.",
        "Platform engineering creates reusable infrastructure.",
        "AI infrastructure requires scalable compute."
    ]

    return random.choice(responses)