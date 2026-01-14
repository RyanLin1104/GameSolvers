

from typing import Generic, TypeVar
from abc import ABC, abstractmethod
from csp_result import CSPResult
from csp import CSP

E = TypeVar("E")

class CSPSolver(ABC):
    """
    Interface to be implemented by CSP solvers.
    """
    @abstractmethod
    def solve(self, csp: CSP[E]) -> CSPResult[E]:
        """
        Solves a given CSP with some algorithm.
        :param csp: The csp to solve.
        :return: The solution to the csp.
        """
        ...
