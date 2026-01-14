# min_conflicts.py


from typing import TypeVar, Optional, List
import random
from cspsolver import CSPSolver
from csp_result import CSPResult
from csp import CSP
from assignment import Assignment

E = TypeVar("E")

class MinConflicts(CSPSolver):
    """
    Implements the min-conflict local search CSP solver
    """

    def solve(self, csp: CSP[E]) -> CSPResult[E]:
        # TODO
        # find reasonable value for max iterations.
        maxSteps = max(10000, 100 * len(csp.variables))  # simple heuristic cap
        return self._minConflicts(csp, maxSteps)

    def _minConflicts(self, csp: CSP[E], maxSteps: int) -> CSPResult[E]:
        """
        Implements the min-conflicts algorithm.
        :param csp: The csp to solve
        :param maxSteps: The max number of steps
        :return: A solution to the csp, or null if none was found.
        """
        # TODO
        # The implementation can pretty much follow the pseudo code
        # in the text book:
        #
        # current <- an initial complete assignment for csp
        current = self._createCompleteAssignment(csp)

        # for i = 1 to max_steps do
        for i in range(1, maxSteps + 1):
            #   if current is a solution for csp then return current
            if csp.isConsistent(current):
                return CSPResult(current, i)
            #   var <- a randomly chosen conflicted variable from csp.VARIABLES
            var = self._getRandomConflictedVariable(current, csp)
            if var is None:
                return CSPResult(current, i)  # no conflicts
            #   value <- the value v for var that minimizes CONFLICTS(var, v, current, csp)
            best_val = None
            best_score = None
            candidates: List[E] = []
            for v in csp.domains[var]:
                score = self._conflicts(var, v, current, csp)
                if best_score is None or score < best_score:
                    best_score = score
                    candidates = [v]
                elif score == best_score:
                    candidates.append(v)
            best_val = random.choice(candidates) if candidates else random.choice(csp.domains[var])
            #   set var = value in current
            current[var] = best_val

        # return failure
        return CSPResult(None, maxSteps)

    def _getRandomConflictedVariable(self, current: Assignment[E], csp: CSP[E]) -> Optional[str]:
        """
        Randomly selects a conflicted variable.
        :param current: The current assignment
        :param csp: The csp
        :return: A randomly chosen conflicted variable.
        """
        # TODO
        # First, you should create an initially empty set of conflicted variables.
        conflicted = set()
        # Then, iterate over all constraints, and if it is not consistent, add
        # all the variables from its scope to the set of conflicted variables.
        for cons in csp.constraints:
            if not cons.isConsistent(current):
                for v in cons.getScope():
                    conflicted.add(v)
        # Afterwards, just return a randomly selected one of them. (Hint: make
        # sure that variables that appear in multiple constraints are not
        # selected with a higher probability, they should be selected unbiased).
        if not conflicted:
            return None
        return random.choice(list(conflicted))

    def _createCompleteAssignment(self, csp: CSP[E]) -> Assignment[E]:
        """
        Creates an assignment in which every variable is assigned a value from its domain.
        :param csp: The underlying csp that defines the domains and the variables
        :return: A complete assignment
        """
        # TODO
        # create a new assignment and randomly assign a value to every
        # variable from its domain.
        a = Assignment[E]()
        for var in csp.variables:
            a[var] = random.choice(csp.domains[var])
        return a

    def _conflicts(self, var: str, value: E, current: Assignment[E], csp: CSP[E]) -> int:
        """
        Computes the number of conflict based on an assignment, but with one variable
        set to a specific value.
        :param var: The variable to be checked
        :param value: The value to be checked
        :param current: The current assignment used as basis
        :param csp: The csp problem
        :return: The number of conflict given the current assignment, but with var=value
        """
        # TODO
        # You might want to temporarily modify the assignment
        # to set var = value (undo this afterwards!). Then
        # iterate over all constraints and count the number of
        # inconsistent constraints.
        old = current.get(var, None)
        current[var] = value
        cnt = 0
        for cons in csp.constraints:
            if not cons.isConsistent(current):
                cnt += 1
        # restore
        if old is None:
            current.pop(var, None)
        else:
            current[var] = old
        return cnt
