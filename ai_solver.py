from game import generate_codes, get_feedback
from solver import filter_candidates
from heuristic import select_best_guess


def ai_solver(secret, verbose=True, return_history=False):
    candidates = generate_codes()
    attempts = 0
    history = []

    while candidates:

        # select the best guess using heuristic scoring
        guess = select_best_guess(candidates)
        attempts += 1

        # receives feedback from the game
        feedback = get_feedback(secret, guess)

        # removes inconsistent combinations
        candidates = filter_candidates(
            candidates, guess, feedback
        )

        # store each guess for the user interface
        history.append({
            "guess": guess,
            "feedback": feedback,
            "remaining": len(candidates)
        })

        if verbose:
            print(f"Guess {attempts}: {guess}")
            print(f"Feedback: {feedback}")
            print(f"Remaining candidates: {len(candidates)}")
            print()

        # checks if the secret code is solved
        if feedback == (4, 0):
            if verbose:
                print(f"Code solved in {attempts} guesses!")

            if return_history:
                return history

            return attempts


if __name__ == "__main__":
    secret = ("P", "O", "B", "G")
    ai_solver(secret)