from utils import moves, load_history, save_history, ai_choice, decide_winner

scores = {"user": 0, "ai": 0, "ties": 0}
history = load_history()

print("Rock-Paper-Scissors AI — type rock/paper/scissors. 'quit' to exit, 'reset' to clear history.\n")

while True:
    user = input("Your move: ").strip().lower()
    if user == "quit":
        print("Bye 👋 Game over!")
        save_history(history)
        break
    if user == "reset":
        history = {m: 0 for m in moves}
        scores = {"user": 0, "ai": 0, "ties": 0}
        print("Stats reset.\n")
        continue
    if user not in moves:
        print("Invalid! Use rock/paper/scissors.\n")
        continue

    history[user] += 1
    ai = ai_choice(history)
    result = decide_winner(user, ai)

    if result == "tie":
        scores["ties"] += 1
        print(f"AI chose {ai} — Tie!\n")
    elif result == "user":
        scores["user"] += 1
        print(f"AI chose {ai} — You win 🎉\n")
    else:
        scores["ai"] += 1
        print(f"AI chose {ai} — AI wins 🤖\n")

    print(
        f"Scores → You: {scores['user']} | AI: {scores['ai']} | Ties: {scores['ties']}")
