

from typing import TypeVar, Generic, List, Optional
from cspsolver import CSPSolver
from assignment import Assignment
from csp import CSP
from inference import Inference  # expects you to provide inference.py later
from csp_result import CSPResult

E = TypeVar("E")

class BacktrackingCSPSolver(CSPSolver):
    """
    A class implementing the backtracking CSP algorithm.
    """
    def __init__(self) -> None:
        self.iterationCount: int = 0

    def solve(self, csp: CSP[E]) -> "CSPResult[E]":
        """
        Initiates the backtracking search for this CSP.
        :return: A consistent assignment for this CSP
        """
        self.iterationCount = 0
        finalAssignment = self._backtrack(csp, Assignment[E]())
        return CSPResult(finalAssignment, self.iterationCount)

    def selectUnassignedVariable(self, csp: CSP[E], assignment: Assignment[E]) -> Optional[str]:
        """
        Selects an unassigned variable. For this algorithm, it can be just the first, or a
        randomly chosen unassigned variable.
        :param assignment: The assignment for which to determine an unassigned variable
        :return: A variable that is not assigned yet.
        """
        # TODO
        #  Return any unassigned variable. For the generic backtracking search
        #  you can e.g. return a randomly chosen unassigned variable, or just the
        #  first one.
        for v in csp.variables:
            if v not in assignment:
                return v
        return None  # none left

    def orderDomainValues(self, csp: CSP[E], variable: str, assignment: Assignment[E]) -> List[E]:
        """
        This method returns the values of the domain of a variable in
        a specific order. Can be used to implement e.g. least-constraining-value heuristic.
        For this algorithm, it can be in any order, e.g. the arbitrary order in which they are
        stored in the csp.
        :param variable: The variable for which the domain values should be returned
        :param assignment: The current assignment
        :return: An ordering of all domain values of the given variable.
        """
        return list(csp.domains[variable])

    def inference(self, csp: CSP[E], assignment: Assignment[E], var: str, value: E) -> Inference[E]:
        """
        This method returns some inference, which is basically a set of domain values that can be safely
        deleted from the domains of the csp. To be used to implement e.g. forward-checking heuristic.
        If it returns null this means there is some failure and we should back-track.
        For this algorithm, it can always return an empty inference.
        :param assignment: The current assignment
        :param var: The selected variable
        :param value: The value for the given variable
        :return: An inference based on the current state of the csp, or null if there is a failure.
        """
        # return an empty inference. We cannot return null, because this has a different meaning.
        return Inference[E]()

    def _backtrack(self, csp: CSP[E], assignment: Assignment[E]) -> Optional[Assignment[E]]:
        """
        Actual recursive implementation of the backtracking search. The
        implementation can pretty much follow the pseudo-code in the text book.
        Basically, the algorithm can be implemented using almost only calls to the other
        methods of this and the other classes.
        :param assignment: The current assignment
        :return: The updated assignment, or null if there is no valid assignment
        """
        self.iterationCount += 1

        # TODO
        #  The implementation can follow very much the pseudo code in the book:
        #
        #  if assignment is complete then return assignment
        if assignment.isComplete(csp):
            return assignment

        #  var <- SELECT-UNASSIGNED-VARIABLE(csp)
        var = self.selectUnassignedVariable(csp, assignment)
        if var is None:
            return assignment  # safeguard

        #  for each value in ORDER-DOMAIN-VALUES(var, assignment, csp) do
        for value in self.orderDomainValues(csp, var, assignment):
            #  if value is consistent with assignment then
            assignment[var] = value
            if csp.isConsistent(assignment):
                #  inferences <- INFERENCE(csp, var, value)
                inf = self.inference(csp, assignment, var, value)
                #  if inferences != failure then
                if inf is not None:
                    #  add inferences to csp
                    inf.reduceDomain(csp)
                    #  result <- BACKTRACK(assignment, csp)
                    result = self._backtrack(csp, assignment)
                    #  remove inferences from csp
                    inf.restoreDomain(csp)
                    #  if result != failure then return result
                    if result is not None:
                        return result
            #  remove {var = value} from assignment
            assignment.pop(var, None)

        #  return failure
        return None
