"Elimates possible secret codes that are inconsistent with recieved feedback"
"Canidates: List of remaining possible secret codes"
"Guess: AI's most recent guess"
"Feedback: Feedback recieved from game"
"Remaining: List of combinations that are still possible"
from game import generate_codes, get_feedback
from sortedcontainers import SortedSet

# AIMA CSP Implementation
# Source: https://github.com/aimacode/aima-python
# Original authors: AIMA Python contributors

class NaryCSP:
    """
    A nary-CSP consists of:
    domains     : a dictionary that maps each variable to its domain
    constraints : a list of constraints
    variables   : a set of variables
    var_to_const: a variable to set of constraints dictionary
    """

    def __init__(self, domains, constraints):
        self.variables = set(domains)
        self.domains = domains
        self.constraints = constraints
        self.var_to_const = {
            var: set() for var in self.variables
        }

        for con in constraints:
            for var in con.scope:
                self.var_to_const[var].add(con)

    def __str__(self):
        return str(self.domains)

    def display(self, assignment=None):
        if assignment is None:
            assignment = {}
        print(assignment)

    def consistent(self, assignment):
        return all(
            con.holds(assignment)
            for con in self.constraints
            if all(v in assignment for v in con.scope)
        )


class Constraint:
    """
    A Constraint consists of:
    scope    : a tuple of variables
    condition: a function that can applied to a tuple of values
    for the variables.
    """

    def __init__(self, scope, condition):
        self.scope = scope
        self.condition = condition

    def __repr__(self):
        return self.condition.__name__ + str(self.scope)

    def holds(self, assignment):
        return self.condition(
            *tuple(assignment[v] for v in self.scope)
        )


def no_heuristic(to_do):
    """Return the to_do arc set unchanged (no ordering heuristic for GAC)."""
    return to_do


def sat_up(to_do):
    """Order the to_do arc set so that constraints with the
    smallest scope are processed first."""
    return SortedSet(
        to_do,
        key=lambda t: 1 / len([var for var in t[1].scope])
    )


class ACSolver:
    """Solves a CSP with arc consistency and domain splitting."""

    def __init__(self, csp):
        self.csp = csp

    def GAC(self, orig_domains=None, to_do=None,
            arc_heuristic=sat_up):

        if orig_domains is None:
            orig_domains = self.csp.domains

        if to_do is None:
            to_do = {
                (var, const)
                for const in self.csp.constraints
                for var in const.scope
            }
        else:
            to_do = to_do.copy()

        domains = orig_domains.copy()
        to_do = arc_heuristic(to_do)
        checks = 0

        while to_do:
            var, const = to_do.pop()

            other_vars = [
                ov for ov in const.scope if ov != var
            ]

            new_domain = set()

            if len(other_vars) == 0:

                for val in domains[var]:
                    if const.holds({var: val}):
                        new_domain.add(val)

                    checks += 1

            elif len(other_vars) == 1:

                other = other_vars[0]

                for val in domains[var]:
                    for other_val in domains[other]:

                        checks += 1

                        if const.holds({
                            var: val,
                            other: other_val
                        }):
                            new_domain.add(val)
                            break

            else:

                for val in domains[var]:

                    holds, checks = self.any_holds(
                        domains,
                        const,
                        {var: val},
                        other_vars,
                        checks=checks
                    )

                    if holds:
                        new_domain.add(val)

            if new_domain != domains[var]:

                domains[var] = new_domain

                if not new_domain:
                    return False, domains, checks

                add_to_do = self.new_to_do(
                    var, const
                ).difference(to_do)

                to_do |= add_to_do

        return True, domains, checks

    def new_to_do(self, var, const):

        return {
            (nvar, nconst)
            for nconst in self.csp.var_to_const[var]
            if nconst != const
            for nvar in nconst.scope
            if nvar != var
        }

    def any_holds(self, domains, const, env,
                  other_vars, ind=0, checks=0):

        if ind == len(other_vars):
            return const.holds(env), checks + 1

        else:
            var = other_vars[ind]

            for val in domains[var]:

                env[var] = val

                holds, checks = self.any_holds(
                    domains,
                    const,
                    env,
                    other_vars,
                    ind + 1,
                    checks
                )

                if holds:
                    return True, checks

            return False, checks

# Mastermind CSP Solver
        
# Eliminates possible secret codes that are inconsistent
# with received feedback.
# Candidates: List of remaining possible secret codes
# Guess: AI's most recent guess
# Feedback: Feedback received from game
# Remaining: List of combinations that are still possible

def filter_candidates(candidates, guess, feedback):

    if not candidates:
        return []

    # Define the domain of possible secret codes
    domains = {
        "code": set(candidates)
    }

    # Define the feedback constraint
    constraints = [
        Constraint(
            ("code",),
            lambda code: get_feedback(code, guess) == feedback
        )
    ]

    # Create the constraint satisfaction problem
    csp = NaryCSP(domains, constraints)

    # Initialize the AIMA arc consistency solver
    solver = ACSolver(csp)

    # Apply generalized arc consistency
    consistent, reduced_domains, checks = solver.GAC()

    # Return an empty list if no valid candidates remain
    if not consistent:
        return []

    # Preserve the original candidate ordering
    remaining = [
        candidate for candidate in candidates
        if candidate in reduced_domains["code"]
    ]

    return remaining

# Tester Code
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

    # Should return 72 after filtering