import random

moves = ["rock", "paper", "scissors"]
counter = {"rock": "paper", "paper": "scissors", "scissors": "rock"}

# Transition table
transitions = {m: {n: 0 for n in moves} for m in moves}
last_user = None


def record(prev, curr):
    global transitions
    if prev:
        transitions[prev][curr] += 1


def predict_next(prev):
    if not prev or sum(transitions[prev].values()) == 0:
        return random.choice(moves)
    return max(transitions[prev], key=transitions[prev].get)


def ai_markov(prev_user):
    predicted = predict_next(prev_user)
    return counter[predicted]
