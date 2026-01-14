

from typing import List, Dict, TypeVar, Generic
from constraint import Constraint
from assignment import Assignment

E = TypeVar("E")

class CSP(Generic[E]):
    """
    A class representing a CSP.
    :param <E>: The type of the values of the variables of the csp.
    """
    def __init__(self) -> None:
        self.variables: List[str] = []          # The set of variables
        self.domains: Dict[str, List[E]] = {}   # A mapping of variables to their domains
        self.constraints: List[Constraint] = [] # The constraints that define the csp

    def isConsistent(self, assignment: Assignment[E]) -> bool:
        """
        Checks whether an assignment is consistent with all constraints of this CSP.
        :param assignment: The assignment to be checked
        :return: Whether all constraints are fulfilled
        """
        # TODO
        #  Check if every single constraint is consistent
        #  with the assignment.
        for cons in self.constraints:
            if not cons.isConsistent(assignment):
                return False
        return True
