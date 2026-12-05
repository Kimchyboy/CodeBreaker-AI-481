# CodeBreaker AI

CPSC 481 – Artificial Intelligence

**Team Members:** Ananya Karthi and Eugene Kim

## About the Project

For our project, we created an AI solver for Mastermind. The user selects four different colors out of six available colors, and the computer tries to guess the correct combination.

We developed two solvers: a random solver and a heuristic-based solver. Both use feedback to eliminate possible combinations, but the heuristic solver scores potential guesses before choosing one. We also used the AIMA textbook's CSP code for constraint filtering.

## Project Files

- `game.py` - Generates possible codes and calculates feedback.
- `solver.py` - Filters possible codes using the textbook CSP algorithm.
- `random_solver.py` - Selects random guesses from the remaining candidates.
- `heuristic.py` - Scores guesses and selects the best one.
- `ai_solver.py` - Runs the intelligent code breaker.
- `evaluation.py` - Tests and compares both solvers.
- `app.py` - Streamlit game interface and performance graphs.
- `evaluation_original.csv` - Initial evaluation results.
- `evaluation_pre_csp.csv` - Results before textbook CSP integration.
- `evaluation_results.csv` - Final evaluation results.
- `requirements.txt` - Libraries needed to run the project.
- `.streamlit/config.toml` - Interface colors and theme.
- `.gitignore` - Excludes unnecessary files from GitHub.

## How to Run

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

Start the application:

```bash
python -m streamlit run app.py
```

Select four different colors and click "Crack code" to see how the AI solves the combination.

To run the performance evaluation:

```bash
python evaluation.py
```

This will update `evaluation_results.csv`.

## Results

We tested both solvers using all 360 possible secret codes, with 10 trials per code for the random solver.

**Heuristic Solver**
- Games tested: 360
- Average guesses: 4.053
- Maximum guesses: 6
- Average runtime: 0.118483 seconds

**Random Solver**
- Games tested: 3,600
- Average guesses: 4.147
- Maximum guesses: 6
- Average runtime: 0.001655 seconds

The heuristic solver used 2.28% fewer guesses on average but took longer because it evaluates potential guesses before selecting one. Feedback calculations were cached across games during testing.

## Tools Used

Python, Streamlit, Pandas, and SortedContainers.

## References

- [AIMA Textbook Code](https://github.com/aimacode/aima-python)
- [Streamlit](https://docs.streamlit.io/)
- [Pandas](https://pandas.pydata.org/docs/)
- [SortedContainers](https://grantjenks.com/docs/sortedcontainers/)