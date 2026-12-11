"""
Greedy with correction for the restricted stowage-plan relocation problem.
<2019> <heuristic> <restricted> <single-bay> <CRP-Stow-R>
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
  note = {One deterministic construction with MinW4CB and MinMax4CB, then correction of suspicious relocations.},
}
"""

from algorithms.ALGORITHM import Algorithm
from .minw4cb import relocations


class GRC(Algorithm):
    compatible_problems = ["CRP-Stow-R"]

    def main(self):
        moves = relocations(
            self.problem.stacks,
            self.problem.max_tiers,
            moved=self.parameter("moved", 2, int),
            block=self.parameter("block", 1, int),
        )
        return self.problem.replay(moves)
