# inference.py


from typing import Dict, Set, TypeVar, Generic
from csp import CSP

E = TypeVar("E")

class Inference(Generic[E], dict[str, Set[E]]):
    """
    A class implementing some inference on the domains of some variables of a CSP.
    Maps variable name -> set of values to remove/restore.
    """

    def reduceDomain(self, csp: CSP[E]) -> None:
        """
        Applies the inference to the csp, effectively modifying the
        domains according to the inferences.
        :param csp: The csp to be modified.
        """
        for var, to_remove in self.items():
            # remove all listed values from the domain
            csp.domains[var] = [v for v in csp.domains[var] if v not in to_remove]

    def restoreDomain(self, csp: CSP[E]) -> None:
        """
        Undoes the changes of an inference to a csp, effectively
        restoring the domain values that were previously changed.
        :param csp:
        """
        for var, to_add in self.items():
            # add back removed values (avoid duplicates)
            existing = set(csp.domains[var])
            for v in to_add:
                if v not in existing:
                    csp.domains[var].append(v)
                    existing.add(v)
