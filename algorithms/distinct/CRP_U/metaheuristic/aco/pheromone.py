"""
Pheromone matrix for the CRP-U ant colony.

------------------------------- Reference --------------------------------
@article{jovanovic2019efficient,
  author = {Jovanović, R. and Tuba, M. and Voß, S.},
  title = {An efficient ant colony optimization algorithm for the blocks relocation problem},
  journal = {European Journal of Operational Research},
  volume = {274},
  pages = {78--90},
  year = {2019},
}
"""

from typing import List, Tuple

import numpy as np

Solution = List[Tuple[int, int, int, int]]


def val(cost: float, lb: float) -> float:
    return 1.0 / max(cost - lb + 1.0, 1.0)


def initial(cost: float, lb: float, n_total: int, n_stacks: int, max_moves: int) -> Tuple[np.ndarray, float]:
    tau_0 = val(cost, lb) / n_stacks
    tau_min = tau_0 / n_stacks
    return np.full((n_total, n_total + n_stacks, max_moves + 1, n_total), tau_0, dtype=np.float32), tau_min


def _cells(solution: Solution):
    for container, label, count, target in solution:
        yield container - 1, label - 1, count, target - 1


def local_update(pheromone: np.ndarray, solution: Solution, phi: float, tau_min: float) -> None:
    for cell in _cells(solution):
        pheromone[cell] = max(np.float32(tau_min), np.float32(pheromone[cell] * phi))


def global_update(pheromone: np.ndarray, best: Solution, cost: float, lb: float, rho: float,
                  n_stacks: int) -> float:
    val_b = val(cost, lb)
    tau_min = val_b / (n_stacks ** 2)
    for cell in _cells(best):
        pheromone[cell] = max(np.float32(tau_min), np.float32((1.0 - rho) * pheromone[cell] + rho * val_b))
    return tau_min


def reinitialise(pheromone: np.ndarray, cost: float, lb: float, n_stacks: int) -> None:
    pheromone[:] = np.float32(val(cost, lb) / n_stacks)
