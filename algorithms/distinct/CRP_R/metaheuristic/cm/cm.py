"""
Corridor method for CRP-R
<2011> <metaheuristic> <restricted> <single-bay> <CRP-R>
delta --- 2 --- Stacks kept in the corridor
time_limit --- 5.0 --- CPU time limit in seconds
seed --- 0 --- Random seed
operator --- min_max --- Greedy completion rule

------------------------------- Reference --------------------------------
@article{caserta2011applying,
  author = {Caserta, M. and Voß, S. and Sniedovich, M.},
  title = {Applying the corridor method to a blocks relocation problem},
  journal = {OR Spectrum},
  volume = {33},
  pages = {915--929},
  year = {2011},
}
"""

from __future__ import annotations

import importlib
import time

import numpy as np

from algorithms.ALGORITHM import Algorithm

from .greedy import greedy
from .trajectory import trajectory


class CM(Algorithm):

    def main(self):
        delta = self.parameter("delta", 2, int)
        time_limit = self.parameter("time_limit", 5.0, float)
        rng = np.random.default_rng(self.parameter("seed", 0, int))
        name = self.parameter("operator", "min_max", str)
        module = importlib.import_module("algorithms.distinct.CRP_R.utility.operator." + name)
        choose_destination = module.choose_destination

        stacks = self.problem.stacks
        n_total = self.problem.num_containers
        max_tiers = self.problem.max_tiers
        best, best_cost = greedy(
            stacks, n_total, max_tiers, choose_destination,
        )
        started = time.process_time()

        def expired() -> bool:
            return time.process_time() - started >= time_limit

        while not expired():
            best, best_cost = trajectory(
                stacks, n_total, delta, max_tiers,
                best, best_cost, rng, expired, choose_destination,
            )
        return self.problem.replay(
            (move.source[0], move.destination[0]) for move in best if move.destination is not None
        )