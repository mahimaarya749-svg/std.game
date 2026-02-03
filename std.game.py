import streamlit as st
import random

st.title("🎮 STD Game (Situation / Truth / Dare) - 2 Players 🎮")

situations = [
    "Suppose time stops for 1 hour. What will you do?",
    "Your friend lied to you about something important. What will you do?",
    "If you could erase one memory, which one?",
    "You lose a match but your team wins. How do you react?",
    "If loyalty and honesty clash, which would you choose?",
]

truths = [
    "What is your biggest fear?",
    "What makes you truly happy?",
    "What is your dream?",
    "What is one thing that bothers you secretly?",
    "What emotion do you hide the most?",
]

dares = [
    "Do plank for 10 seconds",
    "Clap your hands 20 times",
    "Tell a funny joke",
    "Drink a glass of water",
    "Speak nonstop for 30 seconds",
]

# Session states
if "player_turn" not in st.session_state:
    st.session_state.player_turn = 1

if "question" not in st.session_state:
    st.session_state.question = ""

if "mode" not in st.session_state:
    st.session_state.mode = ""

st.subheader(f"🧑 Player {st.session_state.player_turn}'s Turn")

choice = st.radio("Choose:", ["Situation", "Truth", "Dare"])

# Generate Question
if st.button("🎯 Generate"):
    if choice == "Situation":
        st.session_state.question = random.choice(situations)
        st.session_state.mode = "Situation"
    elif choice == "Truth":
        st.session_state.question = random.choice(truths)
        st.session_state.mode = "Truth"
    else:
        st.session_state.question = random.choice(dares)
        st.session_state.mode = "Dare"

# Show Question
if st.session_state.question:
    st.markdown(f"### {st.session_state.mode} 📌")
    st.write(st.session_state.question)

    # Answer box
    answer = st.text_area(
        f"✍️ Player {st.session_state.player_turn}, write your answer/reply here:"
    )

    if st.button("✅ Submit Answer"):
        if answer.strip() != "":
            st.success(f"Player {st.session_state.player_turn}'s Answer:")
            st.write(answer)

            # Clear question & switch turn
            st.session_state.question = ""
            st.session_state.player_turn = 2 if st.session_state.player_turn == 1 else 1
        else:
            st.warning("Please write an answer before submitting!")
