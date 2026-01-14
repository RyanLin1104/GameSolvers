# main.py
# Extended to:
#  1) USA Map: Original algorithms benchmark (averaged, 20 trials, with/without initial assignment)
#     -> prints USA solution AFTER the whole benchmark table
#  2) USA Map: Heuristic variants (MRV / Degree / LCV) single run each
#  3) Sudoku: Original + Heuristics single run each
# Also prints each solution (map coloring + sudoku) only once if found.

import time
import statistics as stats
import random
from typing import Dict, Optional

from map_model import Map
from sudoku import Sudoku
from csp import CSP
from csp_result import CSPResult

from backtracking_csp_solver import BacktrackingCSPSolver
from forward_checking_csp_solver import ForwardCheckingCSPSolver
from ac3 import AC3
from min_conflicts import MinConflicts

from heuristic_backtracking_csp_solver import (
    MRVBacktrackingCSPSolver,
    DegreeBacktrackingCSPSolver,
    LCVBacktrackingCSPSolver,
)

# ----------------- Problem builders -----------------

def initCompleteUSMap(map: Map) -> None:
    map.states.append("Alabama")        # 0
    map.states.append("Alaska")         # 1
    map.states.append("Arizona")        # 2
    map.states.append("Arkansas")       # 3
    map.states.append("California")     # 4
    map.states.append("Colorado")       # 5
    map.states.append("Connecticut")    # 6
    map.states.append("Delaware")       # 7
    map.states.append("Florida")        # 8
    map.states.append("Georgia")        # 9
    map.states.append("Hawaii")         # 10
    map.states.append("Idaho")          # 11
    map.states.append("Illinois")       # 12
    map.states.append("Indiana")        # 13
    map.states.append("Iowa")           # 14
    map.states.append("Kansas")         # 15
    map.states.append("Kentucky")       # 16
    map.states.append("Louisiana")      # 17
    map.states.append("Maine")          # 18
    map.states.append("Maryland")       # 19
    map.states.append("Massachusetts")  # 20
    map.states.append("Michigan")       # 21
    map.states.append("Minnesota")      # 22
    map.states.append("Mississippi")    # 23
    map.states.append("Missouri")       # 24
    map.states.append("Montana")        # 25
    map.states.append("Nebraska")       # 26
    map.states.append("Nevada")         # 27
    map.states.append("New Hampshire")  # 28
    map.states.append("New Jersey")     # 29
    map.states.append("New Mexico")     # 30
    map.states.append("New York")       # 31
    map.states.append("North Carolina") # 32
    map.states.append("North Dakota")   # 33
    map.states.append("Ohio")           # 34
    map.states.append("Oklahoma")       # 35
    map.states.append("Oregon")         # 36
    map.states.append("Pennsylvania")   # 37
    map.states.append("Rhode Island")   # 38
    map.states.append("South Carolina") # 39
    map.states.append("South Dakota")   # 40
    map.states.append("Tennessee")      # 41
    map.states.append("Texas")          # 42
    map.states.append("Utah")           # 43
    map.states.append("Vermont")        # 44
    map.states.append("Virginia")       # 45
    map.states.append("Washington")     # 46
    map.states.append("West Virginia")  # 47
    map.states.append("Wisconsin")      # 48
    map.states.append("Wyoming")        # 49

    # Borders (subset from the Java; keep exact structure)
    map.borders.extend([
        (0, 8),(0, 9),(0, 23),(0, 41),
        (2, 4),(2, 27),(2, 30),(2, 43),
        (3, 17),(3, 23),(3, 24),(3, 35),(3, 41),(3, 42),
        (4, 27),(4, 36),
        (5, 15),(5, 26),(5, 30),(5, 35),(5, 43),(5, 49),
        (6, 20),(6, 31),(6, 38),
        (7, 19),(7, 29),(7, 37),
        (8, 9),
        (9, 32),(9, 39),(9, 41),
        (11, 25),(11, 27),(11, 36),(11, 43),(11, 46),(11, 49),
        (12, 13),(12, 14),(12, 16),(12, 24),(12, 48),
        (13, 16),(13, 21),(13, 34),
        (14, 22),(14, 24),(14, 26),(14, 40),(14, 48),
        (15, 24),(15, 26),(15, 35),
        (16, 24),(16, 34),(16, 41),(16, 45),(16, 47),
        (17, 23),(17, 42),
        (18, 28),
        (19, 37),(19, 45),(19, 47),
        (20, 28),(20, 31),(20, 38),(20, 44),
        (21, 34),(21, 48),
        (22, 33),(22, 40),(22, 48),
        (23, 41),
        (24, 26),(24, 35),(24, 41),
        (25, 33),(25, 40),(25, 49),
        (26, 40),(26, 49),
        (27, 36),(27, 43),
        (28, 44),
        (29, 31),(29, 37),
        (30, 35),(30, 42),(30, 43),
        (31, 37),(31, 44),
        (32, 39),(32, 41),(32, 45),
        (33, 40),
        (34, 37),(34, 47),
        (35, 42),
        (36, 46),
        (37, 47),
        (40, 49),
        (41, 45),
        (43, 49),
        (45, 47),
    ])

def initMap(map: Map) -> None:
    map.states.extend([
        "North Carolina","South Carolina","Virginia","Tennessee","Kentucky",
        "West Virginia","Georgia","Alabama","Mississippi","Florida"
    ])
    map.borders.extend([
        (0,1),(0,2),(0,3),(0,6),(1,6),(2,3),(2,4),(2,5),
        (3,4),(3,6),(3,7),(3,8),(4,5),(6,7),(6,9),(7,8),(7,9)
    ])

def initSudoku(sudoku: Sudoku) -> None:
    sudoku.givenValues.update({
        "A3":6,"A4":9,"A5":8,
        "B1":9,"B7":2,"B8":5,"B9":1,
        "C3":4,"C6":1,
        "D5":2,"D6":4,
        "E1":7,"E2":2,"E5":5,"E8":6,"E9":3,
        "F4":1,"F5":7,
        "G4":3,"G7":5,
        "H1":8,"H2":6,"H3":7,"H9":9,
        "I5":9,"I6":7,"I7":1,
    })

def build_map_csp() -> CSP[int]:
    m = Map()
    initCompleteUSMap(m)
    return m.createCSP()

def build_sudoku_csp() -> CSP[int]:
    s = Sudoku()
    initSudoku(s)
    return s.createCSP()

# ----------------- Printing helpers (solutions, only once) -----------------

_map_solution_shown = False
_sudoku_solution_shown = False
_color_names = ["Red", "Green", "Blue", "Yellow"]

def print_map_solution(res: CSPResult[int], states: list[str]) -> None:
    print("\n--- USA Map Coloring Solution ---")
    for name in sorted(states):
        c = res.assignment.get(name, None)
        label = _color_names[c] if isinstance(c, int) and 0 <= c < len(_color_names) else str(c)
        print(f"{name}: {label}")

def show_sudoku_solution_once(res: CSPResult[int]) -> None:
    global _sudoku_solution_shown
    if _sudoku_solution_shown or res.assignment is None:
        return
    print("\n--- Sudoku Solution ---")
    for i in range(9):
        row = chr(ord('A') + i)
        vals = []
        for j in range(9):
            col = chr(ord('1') + j)
            vals.append(str(res.assignment.get(f"{row}{col}", ".")))
        print(" ".join(vals))
    _sudoku_solution_shown = True

# ----------------- Timing wrappers -----------------

def run_once(name: str, solver, csp_builder, show_solution_cb=None) -> tuple[float, CSPResult[int]]:
    """Run a single timed trial and return (ms, result)."""
    csp = csp_builder()
    t0 = time.perf_counter()
    res: CSPResult[int] = solver.solve(csp)
    ms = (time.perf_counter() - t0) * 1000.0
    print(f"{name:<28} {ms:8.1f} ms  solved={res.assignment is not None}  iters={res.iterations}")
    if show_solution_cb and res.assignment is not None:
        show_solution_cb(res)
    return ms, res

def apply_initial_assignment(csp: CSP[int], var: str, value: int) -> None:
    """Clamp one state's domain to a single color value (initial assignment)."""
    if var in csp.domains:
        csp.domains[var] = [value]

def time_original_avg_usa(trials: int = 20, init_var: str = "Tennessee", init_val: int = 1) -> None:
    """
    Table 1: USA, Original Algorithms (averaged, 20 trials), both with and without initial assignment.
    Prints the USA solution after the table (from the first successful run encountered).
    """
    global _map_solution_shown
    print("\n=== Table 1: USA (Original Algorithms, Averaged) ===")
    print(f"Trials per algorithm: {trials}\n")
    hdr = (
        f"{'Algorithm':<22} {'Initial assignment?':<20} "
        f"{'Average runtime (ms)':>22} {'Standard deviation (ms)':>25} "
        f"{'Success count':>15} {'Average iterations':>20}"
    )
    print(hdr)
    print("-" * len(hdr))

    algos = ["Backtracking", "ForwardChecking", "AC3+Backtracking", "MinConflicts"]
    solution_candidate: Optional[tuple[CSPResult[int], list[str]]] = None

    for with_init in (False, True):
        for algo in algos:
            times: list[float] = []
            iters: list[int] = []
            solved_count = 0

            for i in range(trials):
                random.seed(4242 + i)
                # Build fresh CSP
                csp = build_map_csp()
                if with_init:
                    apply_initial_assignment(csp, init_var, init_val)

                # Select solver
                if algo == "Backtracking":
                    solver = BacktrackingCSPSolver()
                elif algo == "ForwardChecking":
                    solver = ForwardCheckingCSPSolver()
                elif algo == "AC3+Backtracking":
                    AC3.ac3(csp)
                    solver = BacktrackingCSPSolver()
                elif algo == "MinConflicts":
                    solver = MinConflicts()
                else:
                    raise ValueError(algo)

                # Time run
                t0 = time.perf_counter()
                res: CSPResult[int] = solver.solve(csp)
                ms = (time.perf_counter() - t0) * 1000.0

                times.append(ms)
                iters.append(res.iterations)
                if res.assignment is not None:
                    solved_count += 1
                    # Save a solution to display AFTER the whole table (first successful only)
                    if solution_candidate is None:
                        solution_candidate = (res, list(csp.variables))

            avg_ms = sum(times) / trials
            sd_ms = stats.pstdev(times) if trials > 1 else 0.0
            avg_iter = int(sum(iters) / trials)
            init_label = "Yes" if with_init else "No"
            print(f"{algo:<22} {init_label:<20} {avg_ms:22.1f} {sd_ms:25.1f} {solved_count:15d} {avg_iter:20d}")

    # Show the (first) USA solution once, AFTER the table
    if not _map_solution_shown and solution_candidate is not None:
        res, states = solution_candidate
        print_map_solution(res, states)
        _map_solution_shown = True

def table_usa_heuristics_single() -> None:
    """Table 2: USA heuristics (MRV / Degree / LCV), single run each."""
    print("\n=== Table 2: USA (Heuristic Variants, Single Run) ===\n")
    print(f"{'Run':<28} {'Runtime (ms)':>14}")
    print("-" * 45)
    ms, _ = run_once("USA MRV (single)", MRVBacktrackingCSPSolver(), build_map_csp)
    ms, _ = run_once("USA Degree (single)", DegreeBacktrackingCSPSolver(), build_map_csp)
    ms, _ = run_once("USA LCV (single)", LCVBacktrackingCSPSolver(), build_map_csp)

def table_sudoku_original_and_heuristics_single() -> None:
    """Table 3: Sudoku original + heuristics, single run each."""
    print("\n=== Table 3: Sudoku (Original + Heuristics, Single Run) ===\n")
    print(f"{'Run':<28} {'Runtime (ms)':>14}")
    print("-" * 45)

    # Original algorithms
    _, res = run_once("Sudoku Backtracking", BacktrackingCSPSolver(), build_sudoku_csp,
                      show_solution_cb=lambda r: show_sudoku_solution_once(r))
    _, res = run_once("Sudoku ForwardChecking", ForwardCheckingCSPSolver(), build_sudoku_csp,
                      show_solution_cb=lambda r: show_sudoku_solution_once(r))
    # AC-3 + Backtracking
    def build_sudoku_ac3() -> CSP[int]:
        csp = build_sudoku_csp()
        AC3.ac3(csp)
        return csp
    _, res = run_once("Sudoku AC3+Backtracking", BacktrackingCSPSolver(), build_sudoku_ac3,
                      show_solution_cb=lambda r: show_sudoku_solution_once(r))
    # Min-Conflicts
    _, res = run_once("Sudoku MinConflicts", MinConflicts(), build_sudoku_csp,
                      show_solution_cb=lambda r: show_sudoku_solution_once(r))

    # Heuristics (single runs)
    _, res = run_once("Sudoku MRV", MRVBacktrackingCSPSolver(), build_sudoku_csp,
                      show_solution_cb=lambda r: show_sudoku_solution_once(r))
    _, res = run_once("Sudoku Degree", DegreeBacktrackingCSPSolver(), build_sudoku_csp,
                      show_solution_cb=lambda r: show_sudoku_solution_once(r))
    _, res = run_once("Sudoku LCV", LCVBacktrackingCSPSolver(), build_sudoku_csp,
                      show_solution_cb=lambda r: show_sudoku_solution_once(r))

# ----------------- Main -----------------

if __name__ == "__main__":
    # 1) USA original algorithms with averaged benchmark (20 trials; with and without initial assignment)
    time_original_avg_usa(trials=20, init_var="Tennessee", init_val=1)

    # 2) USA heuristics (MRV, Degree, LCV) single run table
    table_usa_heuristics_single()

    # 3) Sudoku original + heuristics single-run table (and print sudoku solution once if found)
    table_sudoku_original_and_heuristics_single()
