
import streamlit as st
import random
import string
from collections import Counter

st.set_page_config(
    page_title="Python Mini Projects",
    page_icon="🎮",
    layout="centered"
)

st.title("🎮 Number Guessing Game & Word Counter")
st.write("Two simple Python applications in one place!")

# Initialize game session
if "secret" not in st.session_state:
    st.session_state.secret = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.score = 100
    st.session_state.best_score = 0
    st.session_state.game_over = False
    st.session_state.won = False
    st.session_state.message = "Start guessing!"

st.divider()

# NUMBER GUESSING GAME
st.header("🎯 Number Guessing Game")
st.write("Guess a number between 1 and 100.")
st.write("You have 10 attempts.")

st.metric("Attempts", st.session_state.attempts)
st.metric("Current Score", st.session_state.score)
st.metric("Best Score", st.session_state.best_score)

if not st.session_state.game_over:
    guess = st.number_input(
        "Enter your guess",
        min_value=1,
        max_value=100,
        step=1,
        key="guess_input"
    )

    if st.button("Submit Guess"):
        st.session_state.attempts += 1

        if guess == st.session_state.secret:
            st.session_state.won = True
            st.session_state.game_over = True
            st.session_state.message = "🎉 Congratulations! Correct guess!"

            if st.session_state.score > st.session_state.best_score:
                st.session_state.best_score = st.session_state.score

        elif guess < st.session_state.secret:
            st.session_state.message = "📉 Too Low!"
            st.session_state.score -= 10

        else:
            st.session_state.message = "📈 Too High!"
            st.session_state.score -= 10

        if st.session_state.attempts >= 10 and not st.session_state.won:
            st.session_state.game_over = True
            st.session_state.message = (
                f"Game Over! The number was {st.session_state.secret}"
            )

        st.rerun()

st.info(st.session_state.message)

if st.session_state.game_over:
    if st.session_state.won:
        st.success(
            f"You won in {st.session_state.attempts} attempts!"
        )
        st.write("Final Score:", st.session_state.score)
    else:
        st.error(st.session_state.message)

    if st.button("Play Again"):
        st.session_state.secret = random.randint(1, 100)
        st.session_state.attempts = 0
        st.session_state.score = 100
        st.session_state.game_over = False
        st.session_state.won = False
        st.session_state.message = "Start guessing!"
        st.rerun()

st.divider()

# WORD COUNTER
st.header("📝 Word Counter")
st.write("Enter text or upload a text file to analyze.")

uploaded_file = st.file_uploader(
    "Upload a TXT file",
    type=["txt"]
)

default_text = (
    "Python is a popular programming language. "
    "Python is easy to learn. "
    "Programming helps us solve problems. "
    "Python programming is interesting."
)

if uploaded_file is not None:
    text = uploaded_file.getvalue().decode("utf-8")
else:
    text = st.text_area("Enter your text", value=default_text)

if st.button("Count Words"):
    cleaned_text = text.lower()
    cleaned_text = cleaned_text.translate(
        str.maketrans("", "", string.punctuation)
    )

    words = cleaned_text.split()
    word_count = Counter(words)

    st.subheader("Word Count Results")
    st.metric("Total Words", len(words))
    st.metric("Unique Words", len(word_count))

    st.subheader("Top 10 Most Frequent Words")

    if words:
        for word, count in word_count.most_common(10):
            st.write(f"**{word}** : {count}")
    else:
        st.warning("Please enter some text!")

st.divider()
st.caption("Python Programming Project 02 | Developed by M. Kamali")
