"This is a random solver player (Not AI) to use as a performance metric to compare to our AI"
"Game generates all 360 combinations"
"Randomly Selects a guess from possible combinations"
"Receives feedback from game e.g: (2, 1)"
"Checks if code is solved"
"If not then eliminates combinations that are inconsistent with feedback"
"Repeat until correct"
import random
from game import generate_codes, get_feedback
from solver import filter_candidates


def random_solver(secret):
    "Gemerates all codes"
    candidates = generate_codes()
    attempts = 0

    while candidates:
        "guess = randomly selection from all possible codes (canidates)"
        guess = random.choice(candidates)
        attempts += 1

        "calls get_feedback from game.py"
        feedback = get_feedback(secret, guess)
        "feedback gets number such as (1,2)"

        print(f"Guess {attempts}: {guess}")
        print(f"Feedback: {feedback}")

        "(4,0) Represents solved state"
        if feedback == (4, 0):
            print(f"Code solved in {attempts} guesses!")
            return attempts
        else:
            "sends possible candidates to filter_candidate and gets remaining possible codes based off guess"
            candidates = filter_candidates(
                candidates, guess, feedback
        )

        print(f"Remaining candidates: {len(candidates)}")
        print()


if __name__ == "__main__":
    secret = ("R", "G", "B", "Y")
    random_solver(secret)