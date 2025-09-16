import random
import json
import os

moves = ["rock", "paper", "scissors"]
counter = {"rock": "paper", "paper": "scissors", "scissors": "rock"}

DATA_FILE = os.path.join("data", "history.json")


def load_history():
    if not os.path.exists(DATA_FILE):
        return {"rock": 0, "paper": 0, "scissors": 0}
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_history(history):
    os.makedirs("data", exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump(history, f)


def ai_choice(history):
    if sum(history.values()) == 0:
        return random.choice(moves)
    likely = max(history, key=history.get)
    if random.random() < 0.85:  # 85% counter, 15% random
        return counter[likely]
    return random.choice(moves)


def decide_winner(user, ai):
    if user == ai:
        return "tie"
    if (user == "rock" and ai == "scissors") or \
       (user == "paper" and ai == "rock") or \
       (user == "scissors" and ai == "paper"):
        return "user"
    return "ai"
