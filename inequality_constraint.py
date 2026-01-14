

from typing import List, TypeVar
from constraint import Constraint
from assignment import Assignment

E = TypeVar("E")

class InequalityConstraint(Constraint):
    """
    Implements the inequality constraint of two variables.
    """
    def __init__(self, value1: str, value2: str) -> None:
        self.value1 = value1
        self.value2 = value2

    def getScope(self) -> List[str]:
        # TODO
        # return a list containing value1 and value2
        return [self.value1, self.value2]

    def isConsistent(self, assignment: Assignment[E]) -> bool:
        # TODO
        # Check if the assignment is consistent with the constraint,
        # or if it violates it. It is consistent if the assigned values
        # of the two variables differ. Keep in mind, that if the assignment
        # does not contain an assigned value for both variables, the
        # constraint is not violated, and therefore consistent!
        if self.value1 in assignment and self.value2 in assignment:
            return assignment[self.value1] != assignment[self.value2]
        return True  # not enough info ⇒ not violated

    def __str__(self) -> str:
        return f"{self.value1} != {self.value2}"

    def __eq__(self, o: object) -> bool:
        if o is None or not isinstance(o, InequalityConstraint):
            return False
        return self.value1 == o.value1 and self.value2 == o.value2
