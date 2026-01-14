# forward_checking_csp_solver.py

from typing import TypeVar, Optional, Set
from backtracking_csp_solver import BacktrackingCSPSolver
from inference import Inference
from assignment import Assignment
from csp import CSP

E = TypeVar("E")

class ForwardCheckingCSPSolver(BacktrackingCSPSolver):
    """
    Implements the backtracking search with forward checking.
    """

    def inference(self, csp: CSP[E], assignment: Assignment[E], var: str, value: E) -> Optional[Inference[E]]:
        """
        Implements the actual forward checking. Infers the values to be deleted
        from the domains of some variables based on the given variable and value.
        """
        # TODO
        # Implement the forward checking. You may want to iterate over all
        # constraints to identify those who involve the given variable. Then,
        # iterate over the variables of the scope of the constraint and check
        # if the variable is not yet assigned. If it is not assigned, check all
        # the values of the domain of that variable, and identify those values
        # that are inconsistent with the constraint (therefore, you might temporarily
        # modify the assignment with the value to test, and restore the assignment
        # later on). The inconsistent values should be added to the inference that
        # will be returned. If no value was found at all, then return failure (null in this
        # case).

        inf: Inference[E] = Inference()

        # IMPORTANT: var is already assigned by the caller. Do NOT unassign it here.
        # Ensure the assignment reflects var=value.
        assignment[var] = value

        for cons in csp.constraints:
            scope = cons.getScope()
            if var not in scope:
                continue

            for other in scope:
                if other == var:
                    continue
                if other in assignment:
                    continue  # only prune unassigned vars

                to_remove: Set[E] = set()

                # Try each candidate value for 'other'
                for cand in list(csp.domains[other]):
                    assignment[other] = cand
                    # If the constraint is violated under (var=value, other=cand), prune cand
                    if not cons.isConsistent(assignment):
                        to_remove.add(cand)
                    assignment.pop(other, None)

                # Domain wipe-out ⇒ failure
                if len(to_remove) == len(csp.domains[other]):
                    return None

                if to_remove:
                    if other in inf:
                        inf[other].update(to_remove)
                    else:
                        inf[other] = set(to_remove)

        # DO NOT pop var here — leave it assigned for the caller.
        return inf
