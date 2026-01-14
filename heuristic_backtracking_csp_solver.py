# heuristic_backtracking_csp_solver.py
# Separate heuristic backtracking solvers:
#  - MRVBacktrackingCSPSolver: Minimum Remaining Values (variable choice)
#  - DegreeBacktrackingCSPSolver: Degree heuristic (variable choice)
#  - LCVBacktrackingCSPSolver: Least Constraining Value (value ordering)

from typing import TypeVar, Optional, List, Set
from assignment import Assignment
from csp import CSP
from backtracking_csp_solver import BacktrackingCSPSolver

E = TypeVar("E")

# ---------- common helpers (neighbor discovery) ----------

def _neighbors(csp: CSP[E], var: str) -> Set[str]:
    """All variables that appear with 'var' in any constraint."""
    nbs: Set[str] = set()
    for cons in csp.constraints:
        scope = cons.getScope()
        if var in scope:
            for v in scope:
                if v != var:
                    nbs.add(v)
    return nbs

def _constraints_between(csp: CSP[E], a: str, b: str):
    """Constraints whose scope contains both a and b."""
    out = []
    for cons in csp.constraints:
        scope = cons.getScope()
        if a in scope and b in scope:
            out.append(cons)
    return out

# ---------- MRV ----------

class MRVBacktrackingCSPSolver(BacktrackingCSPSolver):
    """Backtracking with MRV variable selection (no degree tie-breaker)."""
    def selectUnassignedVariable(self, csp: CSP[E], assignment: Assignment[E]) -> Optional[str]:
        unassigned = [v for v in csp.variables if v not in assignment]
        if not unassigned:
            return None
        # pick the var with the smallest domain (ties: first encountered)
        return min(unassigned, key=lambda v: len(csp.domains[v]))

# ---------- Degree ----------

class DegreeBacktrackingCSPSolver(BacktrackingCSPSolver):
    """Backtracking with Degree heuristic (most unassigned neighbors)."""
    def selectUnassignedVariable(self, csp: CSP[E], assignment: Assignment[E]) -> Optional[str]:
        unassigned = [v for v in csp.variables if v not in assignment]
        if not unassigned:
            return None
        # pick the var that has the most unassigned neighbors
        def degree(v: str) -> int:
            return sum(1 for u in _neighbors(csp, v) if u not in assignment)
        return max(unassigned, key=degree)

# ---------- LCV ----------

class LCVBacktrackingCSPSolver(BacktrackingCSPSolver):
    """Backtracking using Least Constraining Value for value ordering."""
    def orderDomainValues(self, csp: CSP[E], variable: str, assignment: Assignment[E]) -> List[E]:
        scores: List[tuple[int, E]] = []
        nbs = [u for u in _neighbors(csp, variable) if u not in assignment]

        for val in csp.domains[variable]:
            # Temporarily assign var = val
            assignment[variable] = val
            eliminated = 0

            for u in nbs:
                # consider only constraints tying (variable, u)
                cons_au = _constraints_between(csp, variable, u)
                if not cons_au:
                    continue
                # Count candidate values for u that would be inconsistent if var=val
                for w in csp.domains[u]:
                    assignment[u] = w
                    if any(not cons.isConsistent(assignment) for cons in cons_au):
                        eliminated += 1
                    assignment.pop(u, None)

            assignment.pop(variable, None)
            scores.append((eliminated, val))

        # LCV: fewer eliminations is better
        scores.sort(key=lambda t: t[0])
        return [v for _, v in scores]
