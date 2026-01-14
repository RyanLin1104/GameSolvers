# sudoku.py


from typing import Dict, List, Set
from csp import CSP
from inequality_constraint import InequalityConstraint

class Sudoku:
    """
    A class representing a sudoku puzzle.
    """
    def __init__(self) -> None:
        self.givenValues: Dict[str, int] = {}

    def createCSP(self) -> CSP[int]:
        """
        Puts this sudoku into a csp. It sets up the constraints and incorporates
        the preset values into the domains of that variables.
        :return: This sudoku represented as a csp.
        """
        csp: CSP[int] = CSP[int]()

        # create variable names
        for i in range(9):
            row = chr(ord('A') + i)
            for j in range(9):
                col = chr(ord('1') + j)
                csp.variables.append(f"{row}{col}")

        # generic domain 1..9
        domain = list(range(1, 10))
        for v in csp.variables:
            csp.domains[v] = list(domain)

        # then replace the domain of given values to that of the given value
        for cell, val in self.givenValues.items():
            csp.domains[cell] = [val]

        # create constraints
        unique = set()
        # For each index i, build row/column/box variable sets and add pairwise ≠
        for i in range(9):
            row_vars = [f"{chr(ord('A') + i)}{chr(ord('1') + j)}" for j in range(9)]
            col_vars = [f"{chr(ord('A') + j)}{chr(ord('1') + i)}" for j in range(9)]
            box_vars = [
                f"{chr(ord('A') + (i // 3) * 3 + j // 3)}{chr(ord('1') + (i % 3) * 3 + (j % 3))}"
                for j in range(9)
            ]
            for j in range(9):
                for k in range(j + 1, 9):
                    for (a, b) in ((row_vars[j], row_vars[k]),
                                   (col_vars[j], col_vars[k]),
                                   (box_vars[j], box_vars[k])):
                        key = f"{a}|{b}"
                        if key not in unique:
                            unique.add(key)
                            csp.constraints.append(InequalityConstraint(a, b))
        return csp
