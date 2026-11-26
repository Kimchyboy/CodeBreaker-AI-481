"Elimates possible secret codes that are inconsistent with recieved feedback"
from game import generate_codes, get_feedback



"Canidates: List of remaining possible secret codes"
"Guess: AI's most recent guess"
"Feedback: Feedback recieved from game"
"Remaining: List of combinations that are still possible"
def filter_candidates(candidates, guess, feedback):
    remaining = []

    for candidate in candidates:
        if get_feedback(candidate, guess) == feedback:
            remaining.append(candidate)

    return remaining

"Tester code"
if __name__ == "__main__":
    candidates = generate_codes()

    guess = ("R", "B", "G", "P")
    feedback = (1, 2)

    print("Before filtering:", len(candidates))

    candidates = filter_candidates(
        candidates, guess, feedback
    )

    print("After filtering:", len(candidates))
    print("Remaining candidates:", candidates)
    "Should return 72 After filtering"