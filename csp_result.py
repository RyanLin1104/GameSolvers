

from typing import Generic, TypeVar, Optional
from assignment import Assignment

E = TypeVar("E")

class CSPResult(Generic[E]):
    """
    The class that is returned by CSP solvers. Contains the actual assignment
    (or null if there is none), and the number of iterations it took.
    :param <E>: The type of the values of variables of the underlying CSP.
    """
    def __init__(self, assignment: Optional[Assignment[E]], iterations: int) -> None:
        self.assignment = assignment
        self.iterations = iterations

    def __str__(self) -> str:
        result = ""
        result = "Iterations: " + str(self.iterations) + "\n"
        result += str(self.assignment)
        return result
