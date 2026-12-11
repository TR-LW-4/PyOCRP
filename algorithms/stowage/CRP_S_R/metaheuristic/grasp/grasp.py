"""
GRASP for the restricted stowage-plan relocation problem.
<2019> <metaheuristic> <restricted> <single-bay> <CRP-Stow-R>
iterations --- 100 --- Randomized constructions; the shortest one is kept
seed --- 0 --- Seed for tie breaks
moved --- 2 --- A container relocated at least this many times is corrected
block --- 1 --- Block length that makes an earlier relocation suspicious

------------------------------- Reference --------------------------------
@article{jovanovic2019grasp,
  author = {Jovanović, R. and Tanaka, S. and Nishi, T. and Voß, S.},
  title = {A GRASP approach for solving the Blocks Relocation Problem with Stowage Plan},
  journal = {Flexible Services and Manufacturing Journal},
  volume = {31},
  pages = {702--729},
  year = {2019},
  note = {Each iteration builds one randomized construction. Ties in MinW4CB and MinMax4CB are broken at random; correction after each construction stays deterministic.},
}
"""

import random

from algorithms.ALGORITHM import Algorithm
from .minw4cb import relocations


class GRASP(Algorithm):
    compatible_problems = ["CRP-Stow-R"]

    def main(self):
        iterations = self.parameter("iterations", 100, int)
        rng = random.Random(self.parameter("seed", 0, int))
        moved = self.parameter("moved", 2, int)
        block = self.parameter("block", 1, int)
        best = None
        for _ in range(iterations):
            moves = relocations(
                self.problem.stacks,
                self.problem.max_tiers,
                moved=moved,
                block=block,
                rng=rng,
            )
            if best is None or len(moves) < len(best):
                best = moves
        return self.problem.replay(best or [])
