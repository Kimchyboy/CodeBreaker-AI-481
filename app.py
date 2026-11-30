import streamlit as st
from ai_solver import ai_solver

st.set_page_config(
    page_title="CodeBreaker AI",
    page_icon=":material/lock:",
    layout="wide"
)

st.title(":material/lock: CodeBreaker AI")
st.subheader("Mastermind Intelligent Code Breaker")

st.write(
    "Choose a secret color combination "
    "and let the AI try to crack your code!"
)

st.divider()

# available colors and their corresponding codes
COLORS = {
    "Red": "R",
    "Green": "G",
    "Blue": "B",
    "Yellow": "Y",
    "Orange": "O",
    "Purple": "P"
}

# secret code selection
st.header("1. Create Your Secret Code")
st.caption("Select four different colors. Repeated colors are not allowed.")

columns = st.columns(4)
selected_colors = []

for i, column in enumerate(columns):
    with column:
        color = st.selectbox(
            f"Position {i + 1}",
            list(COLORS.keys()),
            index=i,
            key=f"color_{i}"
        )

        selected_colors.append(color)

# checks whether the combination is valid
valid_code = len(set(selected_colors)) == 4

if not valid_code:
    st.warning("Please select four unique colors.")

# convert selected colors into the game format
secret = tuple(COLORS[color] for color in selected_colors)

# AI solver starts
if st.button(
    "Start AI Solver",
    type="primary",
    disabled=not valid_code,
    icon=":material/play_arrow:"
):
    with st.spinner("AI is analyzing your secret code..."):
        history = ai_solver(
            secret,
            verbose=False,
            return_history=True
        )

    st.success(f"Secret code cracked in {len(history)} guesses!")