import csv
import io
import random
from contextlib import redirect_stdout
from statistics import mean
from time import perf_counter

from game import generate_codes
from random_solver import random_solver
from ai_solver import ai_solver


def evaluate(random_trials=10, seed=42):
    random.seed(seed)
    results = []
    codes = generate_codes()

    for index, secret in enumerate(codes, start=1):

        # test the intelligent AI solver
        start = perf_counter()
        attempts = ai_solver(secret, verbose=False)
        elapsed = perf_counter() - start

        results.append((
            "Heuristic", "".join(secret),
            1, attempts, elapsed
        ))

        # test the random solver 10 times per code
        for trial in range(1, random_trials + 1):

            # suppress individual guess outputs
            with redirect_stdout(io.StringIO()):
                start = perf_counter()
                attempts = random_solver(secret)
                elapsed = perf_counter() - start

            results.append((
                "Random", "".join(secret),
                trial, attempts, elapsed
            ))

        if index % 30 == 0:
            print(f"Tested {index}/{len(codes)} secret codes")

    return results


def summarize(results):
    averages = {}

    for method in ("Heuristic", "Random"):
        rows = [
            row for row in results
            if row[0] == method
        ]

        guesses = [row[3] for row in rows]
        averages[method] = mean(guesses)

        print(f"\n{method} Solver")
        print(f"Games tested: {len(rows)}")
        print(f"Average guesses: {mean(guesses):.3f}")
        print(f"Minimum guesses: {min(guesses)}")
        print(f"Maximum guesses: {max(guesses)}")
        print(f"Average time: {mean(row[4] for row in rows):.6f} seconds")

    improvement = (
        (averages["Random"] - averages["Heuristic"])
        / averages["Random"]
    ) * 100

    print(f"\nReduction in average guesses: {improvement:.2f}%")


if __name__ == "__main__":
    results = evaluate()
    summarize(results)

    # save results
    with open("evaluation_results.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "method", "secret", "trial",
            "guesses", "seconds"
        ])

        writer.writerows(results)

    print("\nResults saved to evaluation_results.csv")