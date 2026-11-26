"All possible combinations based on 6 colors. Does NOT allow for repeated colors"
from itertools import permutations

COLORS = ["R", "G", "B", "Y", "O", "P"]
CODE_LENGTH = 4


def generate_codes():
    return list(permutations(COLORS, CODE_LENGTH))

"Provides the feedback to the AI in this format: (exact, misplaced)"
"exact: Represents X amount of Correct Color in Correct position"
"misplaced: Represents Y amount Of Correct Colors but in Wrong position"
def get_feedback(secret, guess):
    exact = 0

    "Compare the guess and secret code using zip function"
    "Zip pairs elements of two sequences based off their position and compares then to see if they are equal or not"
    "Returns an array of boolean values"
    "e.g s = {r,g} and g = {g,g} then zip(s,g) = {False, True}"
    "We can sum those to see how many is exact"
    for s, g in zip(secret, guess):
        if s == g:
            exact += 1

    total_matches = len(set(secret) & set(guess))
    misplaced = total_matches - exact

    return exact, misplaced


if __name__ == "__main__":
    all_codes = generate_codes()
    print("Total possible codes:", len(all_codes))

    secret = ("R", "G", "B", "Y")
    guess = ("R", "B", "G", "P")

    print("Feedback:", get_feedback(secret, guess))
    "Should recieve (2,1)"
