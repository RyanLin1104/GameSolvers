
from typing import Generic, TypeVar, Set, List, Deque
from collections import deque
from assignment import Assignment
from csp import CSP

E = TypeVar("E")

class AC3:
    """
    Implements the AC-3 algorithm to make a csp arc consistent.
    """

    class Arc:
        """
        This class represents a single arc for the AC-3 algorithm.
        """
        def __init__(self, value1: str, value2: str) -> None:
            self.value1 = value1
            self.value2 = value2

    @staticmethod
    def ac3(csp: "CSP[E]") -> bool:
        """
        Implements the AC-3 algorithm to make a csp arc consistent.
        :param csp: The csp
        :return: Whether an inconsistency was found (false) or not (true)
        :raises Exception:
        """
        # TODO
        #  First, set up a queue of all arcs. For each constraint (you can assume that
        #  all constraints are binary constraints) add two arcs, one forward, and one
        #  backwards. Then implement the following (taken from text book):
        #
        #  while queue is not empty do
        #    (Xi, Xj) <- REMOVE-FIRST(queue)
        #    if REVISE(csp, Xi, Xj) then
        #      if size of Di = 0 then return false
        #      for each Xk in Xi.NEIGHBORS - {Xj} do
        #        add (Xk, Xi) to queue
        #  return true
        #
        #  Note that Xi and Xj correspond to Arc.value1 and Arc.value2
        #  after some arc has been polled from the queue.
        q: Deque[AC3.Arc] = deque()

        # enqueue both directions for every binary constraint
        for cons in csp.constraints:
            scope = cons.getScope()
            if len(scope) == 2:
                xi, xj = scope[0], scope[1]
                q.append(AC3.Arc(xi, xj))
                q.append(AC3.Arc(xj, xi))

        # Standard AC-3 loop
        while q:
            arc = q.popleft()
            xi, xj = arc.value1, arc.value2
            if AC3._revise(csp, xi, xj):
                if len(csp.domains[xi]) == 0:  # domain wipe-out ⇒ inconsistency
                    return False
                # add all neighbors of xi except xj
                for xk in AC3._neighbors(csp, xi):
                    if xk != xj:
                        q.append(AC3.Arc(xk, xi))
        return True

    @staticmethod
    def _revise(csp: "CSP[E]", var1: str, var2: str) -> bool:
        """
        Implements the revise-routine of the AC-3 algorithm. Effectively iterates
        over all domain values of var1 and checks if there is at least 1 possible value
        for var2 remaining. If not, removes that value from the domain of var1.
        :param csp:
        :param var1:
        :param var2:
        :return:
        """
        # TODO
        #  You may want to use a temporary Assignment to check whether a constraint
        #  is violated by any values for var1 and var2. Iterate over all domain values
        #  of var1. Then iterate over all domain values of var2 and prepare the
        #  temporary assignment accordingly. If all values for var2 produce an
        #  inconsistent assignment, remove the current value from the domain of
        #  var1. Hint: You cannot modify the domain as long as you are iterating over
        #  it, therefore I recommend to temporarily store the values to be deleted in
        #  a list or something, and then delete them all together after you iterated
        #  over all domain values. Also, don't forget to return whether you actually
        #  modified the domain of var1.
        removed = False
        to_delete: List[E] = []

        # collect only constraints that actually connect var1 and var2 (binary)
        cons_12 = [c for c in csp.constraints if set(c.getScope()) == {var1, var2}]

        if not cons_12:
            return False  # nothing to check between var1 and var2

        # iterate a ∈ D(var1)
        for a in list(csp.domains[var1]):
            supported = False
            # try to find a supporting b ∈ D(var2)
            for b in csp.domains[var2]:
                tmp = Assignment[E]()
                tmp[var1] = a
                tmp[var2] = b
                # support exists if all constraints between var1 and var2 are satisfied
                if all(c.isConsistent(tmp) for c in cons_12):
                    supported = True
                    break
            if not supported:
                to_delete.append(a)

        # remove unsupported values
        if to_delete:
            for a in to_delete:
                csp.domains[var1].remove(a)
            removed = True

        return removed

    @staticmethod
    def _neighbors(csp: "CSP[E]", var: str) -> Set[str]:
        """
        Computes the "neighbors" of a variable in a CSP. A variable is
        a neighbor if it is coupled to another variable by a constraint.
        :param csp: The csp
        :param var: The variable the neighbors of which are to be found.
        :return: The neighbors of the given variable.
        """
        # TODO
        #  Iterate over all constraints and check if var is contained
        #  in the constraint's scope. If so, all _other_ variables of
        #  the constraint's scope are neighbors.
        nbs: Set[str] = set()
        for cons in csp.constraints:
            scope = cons.getScope()
            if var in scope:
                for v in scope:
                    if v != var:
                        nbs.add(v)
        return nbs
