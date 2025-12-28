import random

def choose_prompt():
    """
    Randomly choose 'prompt_a.txt' or 'prompt_b.txt'.
    Simulates A/B testing routing.
    """
    return random.choice(["prompt_a.txt", "prompt_b.txt"])