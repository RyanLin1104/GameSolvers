# map_model.py


from typing import List, Tuple
from csp import CSP
from inequality_constraint import InequalityConstraint

class Map:
    """
    A class representing a map of states and borders.
    """
    def __init__(self) -> None:
        # store borders as pairs of indices (i, j)
        self.borders: List[Tuple[int, int]] = []
        self.states: List[str] = []

    def createCSP(self) -> CSP[int]:
        """
        Translates this map into a csp.
        :return: The csp modeling this map.
        """
        csp: CSP[int] = CSP[int]()

        # in Java code, variables = states (same reference); we mirror that
        csp.variables = self.states

        # domain = {0,1,2,3}
        domain = [0, 1, 2, 3]
        for name in self.states:
            csp.domains[name] = list(domain)

        # add inequality constraints for each border
        for (i, j) in self.borders:
            csp.constraints.append(InequalityConstraint(self.states[i], self.states[j]))

        return csp
