"All possible combinations based on 6 colors. Does NOT allow for repeated colors"
from itertools import permutations

COLORS = ["R", "G", "B", "Y", "O", "P"]
CODE_LENGTH = 4


def generate_codes():
    return list(permutations(COLORS, CODE_LENGTH))


def get_feedback(secret, guess):
    exact = sum(s == g for s, g in zip(secret, guess))
    total_matches = len(set(secret) & set(guess))
    misplaced = total_matches - exact

    return exact, misplaced


if __name__ == "__main__":
    all_codes = generate_codes()
    print("Total possible codes:", len(all_codes))

    secret = ("R", "G", "B", "Y")
    guess = ("R", "B", "G", "P")

    print("Feedback:", get_feedback(secret, guess))
