from collections import Counter
from functools import lru_cache
from game import get_feedback, generate_codes


ALL_CODES = generate_codes()


# cache feedback to avoid repeated calculations
@lru_cache(maxsize=None)
def cached_feedback(candidate, guess):
    return get_feedback(candidate, guess)


# calculate expected remaining candidates
def score_guess(guess, candidates):
    feedback_groups = Counter()

    for candidate in candidates:
        feedback = cached_feedback(candidate, guess)
        feedback_groups[feedback] += 1

    score = 0

    for count in feedback_groups.values():
        score += count ** 2

    return score / len(candidates)


# select the most useful guess
def select_best_guess(candidates):

    if len(candidates) == 1:
        return candidates[0]

    best_guess = None
    best_score = float("inf")
    candidate_set = set(candidates)

    for guess in ALL_CODES:
        score = score_guess(guess, candidates)

        if score < best_score:
            best_score = score
            best_guess = guess

        # prefer a possible secret code when scores are equal
        elif score == best_score:
            if guess in candidate_set and best_guess not in candidate_set:
                best_guess = guess

    return best_guess


if __name__ == "__main__":
    candidates = generate_codes()
    best_guess = select_best_guess(candidates)

    print("Total candidates:", len(candidates))
    print("Best guess:", best_guess)
    print("Heuristic score:", score_guess(best_guess, candidates))