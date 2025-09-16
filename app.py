import streamlit as st
from utils import moves, load_history, save_history, ai_choice, decide_winner

st.set_page_config(page_title="Rock-Paper-Scissors AI", layout="centered")

if "history" not in st.session_state:
    st.session_state.history = load_history()
if "scores" not in st.session_state:
    st.session_state.scores = {"user": 0, "ai": 0, "ties": 0}
if "last" not in st.session_state:
    st.session_state.last = {"user": None, "ai": None, "result": None}


def play(user_move):
    st.session_state.history[user_move] += 1
    ai_move = ai_choice(st.session_state.history)
    result = decide_winner(user_move, ai_move)

    if result == "tie":
        st.session_state.scores["ties"] += 1
        outcome = "It's a tie!"
    elif result == "user":
        st.session_state.scores["user"] += 1
        outcome = "You win! 🎉"
    else:
        st.session_state.scores["ai"] += 1
        outcome = "AI wins 🤖"

    st.session_state.last = {"user": user_move,
                             "ai": ai_move, "result": outcome}
    save_history(st.session_state.history)


st.title("🪨📄✂️ Rock-Paper-Scissors AI")
st.write("AI learns your habits and counters them!")

cols = st.columns(3)
for i, move in enumerate(moves):
    with cols[i]:
        if st.button(move.capitalize()):
            play(move)

if st.button("🔄 Reset Stats"):
    st.session_state.history = {m: 0 for m in moves}
    st.session_state.scores = {"user": 0, "ai": 0, "ties": 0}
    st.session_state.last = {"user": None, "ai": None, "result": None}
    save_history(st.session_state.history)

st.markdown("---")
st.subheader("Last Round")
if st.session_state.last["user"]:
    st.write(f"You played **{st.session_state.last['user']}**")
    st.write(f"AI played **{st.session_state.last['ai']}**")
    st.success(st.session_state.last["result"])
else:
    st.info("Play your first round!")

st.subheader("Scoreboard")
st.write(st.session_state.scores)

st.subheader("Your Move History")
st.bar_chart(list(st.session_state.history.values()))
