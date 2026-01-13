import streamlit as st
import random

# Initialize session state
if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.game_over = False

st.title("🎯 Number Guessing Game")

st.write("Guess a number between **1 and 100**")

# Input from user
guess = st.number_input("Enter your number:", min_value=1, max_value=100, step=1)

# Button to submit guess
if st.button("Guess"):
    if not st.session_state.game_over:
        st.session_state.attempts += 1

        if guess > st.session_state.number:
            st.warning("Too high ⬆️")
        elif guess < st.session_state.number:
            st.warning("Too low ⬇️")
        else:
            st.success("🎉 Golu won!")
            st.info(f"Attempts: {st.session_state.attempts}")
            st.session_state.game_over = True

# Restart button
if st.session_state.game_over:
    if st.button("Play Again"):
        st.session_state.number = random.randint(1, 100)
        st.session_state.attempts = 0
        st.session_state.game_over = False
