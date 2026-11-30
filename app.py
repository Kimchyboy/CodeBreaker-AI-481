import streamlit as st
import pandas as pd
from pathlib import Path
from ai_solver import ai_solver


st.set_page_config(
    page_title="CodeBreaker AI",
    page_icon=":material/lock:",
    layout="centered"
)


# Game colors
COLORS = {
    "Red": "R",
    "Green": "G",
    "Blue": "B",
    "Yellow": "Y",
    "Orange": "O",
    "Purple": "P"
}

PEG_COLORS = {
    "R": "#960018",
    "G": "#7BA05B",
    "B": "#72A0C1",
    "Y": "#E4D00A",
    "O": "#ED9121",
    "P": "#856088"
}


# Custom styling
st.markdown("""
<style>
    .block-container {
        max-width: 850px;
        padding-top: 2.5rem;
    }

    .peg {
        display: inline-block;
        width: 29px;
        height: 29px;
        border-radius: 50%;
        margin: 3px;
        border: 1px solid rgba(255, 255, 255, 0.12);
        vertical-align: middle;
    }

    .feedback-peg {
        display: inline-block;
        width: 11px;
        height: 11px;
        border-radius: 50%;
        margin: 2px;
    }

    .board-container {
        width: 100%;
        overflow-x: auto;
    }

    .board-header,
    .board-row {
        display: grid;
        grid-template-columns: 0.6fr 2fr 2fr 1fr;
        align-items: center;
        gap: 12px;
        min-width: 440px;
    }

    .board-header {
        padding: 12px 0;
        font-size: 12px;
        font-weight: 600;
        color: #9CA3AF;
        letter-spacing: 0.5px;
        border-bottom: 1px solid #353B44;
    }

    .board-row {
        padding: 16px 0;
        border-bottom: 1px solid #353B44;
    }

    .board-combination {
        display: flex;
        align-items: center;
        flex-wrap: nowrap;
    }

    .board-feedback {
        display: flex;
        flex-direction: column;
        justify-content: center;
        gap: 4px;
    }

    .feedback-text {
        font-size: 12px;
        color: #9CA3AF;
    }

    .board-number {
        font-size: 15px;
        font-weight: 500;
        font-variant-numeric: tabular-nums;
    }

    .feedback-legend {
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        gap: 18px;
        margin-top: 14px;
        margin-bottom: 10px;
        font-size: 12px;
        color: #9CA3AF;
    }

    .legend-item {
        display: flex;
        align-items: center;
        gap: 5px;
    }
</style>
""", unsafe_allow_html=True)


# Generate colored pegs for a combination
def create_pegs(code):
    pegs = ""

    for color in code:
        pegs += (
            f'<span class="peg" '
            f'style="background:{PEG_COLORS[color]}" '
            f'title="{color}"></span>'
        )

    return pegs


# Display selected colors
def display_pegs(code):
    st.markdown(
        create_pegs(code),
        unsafe_allow_html=True
    )


# Generate feedback pegs
def create_feedback(exact, misplaced):
    pegs = ""

    for i in range(4):

        if i < exact:
            background = "#83B5A7"
            border = "#83B5A7"

        elif i < exact + misplaced:
            background = "#FFFFFF"
            border = "#FFFFFF"

        else:
            background = "#303640"
            border = "#56616B"

        pegs += (
            f'<span class="feedback-peg" '
            f'style="background:{background};'
            f'border:1px solid {border};"></span>'
        )

    return pegs


# Display the AI guessing board
def display_board(history):

    board = (
        '<div class="board-container">'
        '<div class="board-header">'
        '<div>TRY</div>'
        '<div>COMBINATION</div>'
        '<div>FEEDBACK</div>'
        '<div>REMAINING</div>'
        '</div>'
    )

    for i, entry in enumerate(history, start=1):

        exact, misplaced = entry["feedback"]

        guess_pegs = create_pegs(entry["guess"])
        feedback_pegs = create_feedback(exact, misplaced)

        board += (
            '<div class="board-row">'

            f'<div class="board-number">{i:02}</div>'

            f'<div class="board-combination">'
            f'{guess_pegs}</div>'

            '<div class="board-feedback">'
            f'<div>{feedback_pegs}</div>'
            f'<div class="feedback-text">'
            f'{exact} exact · {misplaced} misplaced'
            '</div>'
            '</div>'

            f'<div class="board-number">'
            f'{entry["remaining"]}</div>'

            '</div>'
        )

    board += '</div>'

    st.markdown(board, unsafe_allow_html=True)

    # Feedback legend
    st.markdown("""
    <div class="feedback-legend">
        <div class="legend-item">
            <span class="feedback-peg"
            style="background:#83B5A7;"></span>
            Correct position
        </div>
        <div class="legend-item">
            <span class="feedback-peg"
            style="background:#FFFFFF;"></span>
            Wrong position
        </div>
        <div class="legend-item">
            <span class="feedback-peg"
            style="background:#303640;
            border:1px solid #56616B;"></span>
            No match
        </div>
    </div>
    """, unsafe_allow_html=True)


# Application header
st.caption("CPSC 481 / ARTIFICIAL INTELLIGENCE")
st.title(":material/lock: CodeBreaker")
st.write("A Mastermind game powered by heuristic search.")

play_tab, performance_tab, about_tab = st.tabs([
    "Play",
    "Performance",
    "How it works"
])


# Play tab
with play_tab:

    st.subheader("Set your secret code")
    st.caption("Choose four different colors.")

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
            display_pegs([COLORS[color]])

    secret = tuple(
        COLORS[color] for color in selected_colors
    )

    valid_code = len(set(secret)) == 4

    if not valid_code:
        st.warning("Each position must have a different color.")

    # Store results between Streamlit reruns
    if "history" not in st.session_state:
        st.session_state.history = []

    if "solved_secret" not in st.session_state:
        st.session_state.solved_secret = None

    start_col, reset_col = st.columns([3, 1])

    with start_col:
        start = st.button(
            "Crack code",
            type="primary",
            disabled=not valid_code,
            use_container_width=True
        )

    with reset_col:
        reset = st.button(
            "Clear",
            use_container_width=True
        )

    if reset:
        st.session_state.history = []
        st.session_state.solved_secret = None

    if start:

        with st.spinner("Finding the secret code..."):

            st.session_state.history = ai_solver(
                secret,
                verbose=False,
                return_history=True
            )

            st.session_state.solved_secret = secret

    st.divider()

    history = st.session_state.history

    if history and st.session_state.solved_secret == secret:

        st.subheader("Guessing board")

        display_board(history)

        if history[-1]["feedback"] == (4, 0):

            st.success(
                f"Code solved in {len(history)} guesses.",
                icon=":material/lock_open:"
            )

        # Show how the search space decreases
        st.subheader("Candidate reduction")

        candidate_counts = [360]

        for entry in history:
            candidate_counts.append(entry["remaining"])

        progress = pd.DataFrame({
            "Guess": range(len(candidate_counts)),
            "Remaining candidates": candidate_counts
        })

        st.line_chart(
            progress,
            x="Guess",
            y="Remaining candidates",
            color="#83B5A7"
        )

    else:
        st.caption("Start a game to see the AI's guessing process.")


# Performance tab
with performance_tab:

    st.subheader("Solver comparison")

    st.write(
        "Both solvers were evaluated using all 360 "
        "possible secret combinations."
    )

    results_file = Path(__file__).parent / "evaluation_results.csv"

    if results_file.exists():

        results = pd.read_csv(results_file)

        summary = results.groupby("method").agg(
            Games=("guesses", "count"),
            Average_Guesses=("guesses", "mean"),
            Minimum_Guesses=("guesses", "min"),
            Maximum_Guesses=("guesses", "max"),
            Average_Time=("seconds", "mean")
        )

        heuristic_avg = summary.loc[
            "Heuristic", "Average_Guesses"
        ]

        random_avg = summary.loc[
            "Random", "Average_Guesses"
        ]

        improvement = (
            (random_avg - heuristic_avg) / random_avg
        ) * 100

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Heuristic",
            f"{heuristic_avg:.3f} guesses"
        )

        col2.metric(
            "Random",
            f"{random_avg:.3f} guesses"
        )

        col3.metric(
            "Reduction",
            f"{improvement:.2f}%"
        )

        st.subheader("Average guesses")

        st.bar_chart(
            summary["Average_Guesses"],
            color="#83B5A7"
        )

        st.subheader("Guess distribution")

        distribution = pd.crosstab(
            results["guesses"],
            results["method"],
            normalize="columns"
        ) * 100

        st.bar_chart(
            distribution,
            color=["#83B5A7", "#72A0C1"]
        )

        st.caption(
            "Percentage of games completed in each "
            "number of guesses."
        )

        st.subheader("Average execution time")

        st.bar_chart(
            summary["Average_Time"],
            color="#83B5A7"
        )

        st.caption("Average execution time in seconds.")

        st.subheader("Evaluation summary")

        st.dataframe(
            summary.round(6),
            use_container_width=True
        )

        st.caption(
            "The heuristic uses additional computation "
            "to select more informative guesses. "
            "Cached feedback is reused across games."
        )

    else:
        st.info("Run evaluation.py to generate performance results.")


# About tab
with about_tab:

    st.subheader("Behind the solver")

    st.write(
        "CodeBreaker AI solves Mastermind using "
        "heuristic scoring and constraint satisfaction."
    )

    st.markdown("""
    **Game rules**

    The secret code contains four unique colors chosen
    from six available colors. There are 360 possible
    combinations.

    **Heuristic search**

    The AI evaluates potential guesses by estimating
    how many candidates would remain after receiving
    feedback. It selects the guess with the lowest
    expected number of remaining candidates.

    **Constraint satisfaction**

    After each guess, the program uses the feedback
    to eliminate inconsistent combinations through
    the AIMA textbook's generalized arc consistency
    algorithm.

    **Optimization**

    Feedback calculations are cached to avoid repeating
    the same computations. The heuristic considers all
    possible guesses, including combinations that are
    no longer valid secret codes.
    """)

    st.markdown(
        "[AIMA textbook source code]"
        "(https://github.com/aimacode/aima-python)"
    )


st.divider()
st.caption("CodeBreaker AI | Mastermind | CPSC 481")