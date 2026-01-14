
from typing import TypeVar, Generic, Dict

E = TypeVar("E")

class Assignment(Dict[str, E]):
    """
    An assignment for the variables (or a subset of them) of a csp.
    """

    def isComplete(self, csp: "CSP[E]") -> bool:
        """
        Returns whether all variables of the csp have a value assigned.
        :param csp: The underlying csp
        :return: Whether the assignment is complete.
        """
        # TODO
        #  Check if all variables in the csp are actually contained
        #  in the assignment.
        # simple check: every CSP variable must be present as a key
        return all(v in self for v in csp.variables)
