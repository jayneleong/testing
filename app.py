import random
import streamlit as st

st.set_page_config(page_title="Science Quest", page_icon="🔬", layout="centered")

QUESTIONS = [
    {
        "topic": "Magnets",
        "question": "A freely suspended bar magnet will usually come to rest pointing in which direction?",
        "options": ["East-West", "North-South", "North-East", "South-West"],
        "answer": "North-South",
        "explanation": "A freely suspended magnet aligns itself with the Earth's magnetic field."
    },
    {
        "topic": "Electricity",
        "question": "What is needed for a bulb to light up in a simple circuit?",
        "options": ["An open circuit", "A closed circuit", "A plastic wire", "A broken wire"],
        "answer": "A closed circuit",
        "explanation": "Electric current can only flow when the circuit is complete."
    },
    {
        "topic": "Plants",
        "question": "Which part of the plant absorbs water from the soil?",
        "options": ["Flower", "Stem", "Root", "Leaf"],
        "answer": "Root",
        "explanation": "Roots absorb water and mineral salts from the soil."
    },
    {
        "topic": "Light",
        "question": "A shadow is formed when light is ______.",
        "options": ["reflected", "blocked", "bent", "absorbed by air"],
        "answer": "blocked",
        "explanation": "A shadow forms when an opaque object blocks light."
    },
    {
        "topic": "Heat",
        "question": "Which material is usually a good conductor of heat?",
        "options": ["Wood", "Plastic", "Metal", "Rubber"],
        "answer": "Metal",
        "explanation": "Metals allow heat to pass through them easily."
    },
    {
        "topic": "Water Cycle",
        "question": "What process changes water vapour into liquid water?",
        "options": ["Evaporation", "Condensation", "Melting", "Freezing"],
        "answer": "Condensation",
        "explanation": "Condensation happens when water vapour cools and changes into liquid water."
    },
    {
        "topic": "Human Body",
        "question": "Which organ pumps blood around the body?",
        "options": ["Lungs", "Heart", "Stomach", "Brain"],
        "answer": "Heart",
        "explanation": "The heart pumps blood to all parts of the body."
    },
    {
        "topic": "Forces",
        "question": "Friction usually ______ moving objects.",
        "options": ["speeds up", "slows down", "removes gravity from", "makes invisible"],
        "answer": "slows down",
        "explanation": "Friction is a force that opposes motion."
    },
]

BADGES = [
    (3, "🌱 Science Starter"),
    (6, "🔍 Curious Explorer"),
    (9, "🧪 Science Investigator"),
    (12, "🏆 Science Champion"),
]

def start_new_question():
    st.session_state.current_question = random.choice(QUESTIONS)
    st.session_state.answered = False
    st.session_state.selected = None

if "score" not in st.session_state:
    st.session_state.score = 0
    st.session_state.total = 0
    st.session_state.streak = 0
    start_new_question()

st.title("🔬 Science Quest")
st.write("Answer the science questions, earn points, and build your streak!")

col1, col2, col3 = st.columns(3)
col1.metric("Score", st.session_state.score)
col2.metric("Questions", st.session_state.total)
col3.metric("Streak", st.session_state.streak)

q = st.session_state.current_question

st.subheader(f"Topic: {q['topic']}")
st.markdown(f"### {q['question']}")

choice = st.radio(
    "Choose your answer:",
    q["options"],
    index=None,
    disabled=st.session_state.answered
)

if st.button("Submit Answer", disabled=st.session_state.answered or choice is None):
    st.session_state.answered = True
    st.session_state.selected = choice
    st.session_state.total += 1

    if choice == q["answer"]:
        st.session_state.score += 1
        st.session_state.streak += 1
        st.success("Correct! 🎉")
    else:
        st.session_state.streak = 0
        st.error(f"Not quite. The correct answer is: {q['answer']}")

    st.info(q["explanation"])

if st.session_state.answered:
    st.write("---")
    if st.session_state.selected == q["answer"]:
        st.balloons()

    badge = "Keep going!"
    for points, title in BADGES:
        if st.session_state.score >= points:
            badge = title

    st.write(f"Current Badge: **{badge}**")

    if st.button("Next Question ➡️"):
        start_new_question()
        st.rerun()

with st.sidebar:
    st.header("Game Menu")

    st.write("How to play:")
    st.write("1. Read the question.")
    st.write("2. Choose an answer.")
    st.write("3. Learn from the feedback.")
    st.write("4. Try to build your streak!")

    if st.button("Reset Game"):
        st.session_state.score = 0
        st.session_state.total = 0
        st.session_state.streak = 0
        start_new_question()
        st.rerun()
