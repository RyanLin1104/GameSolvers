

from typing import List, TypeVar, Generic
from abc import ABC, abstractmethod
from assignment import Assignment

E = TypeVar("E")

class Constraint(ABC):
    """
    An interface that must be implemented by any constraint for the CSP.
    """
    @abstractmethod
    def getScope(self) -> List[str]:
        ...

    @abstractmethod
    def isConsistent(self, assignment: Assignment[E]) -> bool:
        """
        To be implemented by actual constraints. Tells whether the constraint
        is fulfilled by the given assignment.
        :param assignment: The assignment to be checked
        :return: Whether the constrained is fulfilled
        """
        ...
