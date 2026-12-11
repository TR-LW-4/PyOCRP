"""
Greedy heuristic for the block relocation problem with a stowage plan.
<2019> <heuristic> <restricted> <single-bay> <CRP-Stow-R>

------------------------------- Reference --------------------------------
@article{tanaka2019exact,
  author = {Tanaka, S. and Voß, S.},
  title = {An exact algorithm for the block relocation problem with a stowage plan},
  journal = {European Journal of Operational Research},
  volume = {279},
  pages = {767--781},
  year = {2019},
  note = {Section 6.3. The constructed sequence only relocates containers above the chosen target, so it is feasible for the restricted problem and a feasible upper bound for the unrestricted problem.},
}
"""

from algorithms.ALGORITHM import Algorithm
from .greedy import relocations


class TV(Algorithm):
    compatible_problems = ["CRP-Stow-R"]

    def main(self):
        moves = relocations(
            self.problem.stacks,
            self.problem.max_tiers,
            self.problem.vessel_heights,
        )
        return self.problem.replay(moves)
