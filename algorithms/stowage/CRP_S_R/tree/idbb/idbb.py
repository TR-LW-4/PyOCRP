"""
Branch-and-bound for the restricted block relocation problem with a stowage plan.
<2019> <exact> <restricted> <single-bay> <CRP-Stow-R>
lb_mode --- lbr --- Lower bound: lb2c, lb2c4c, or lbr
time_limit --- 0 --- Time limit (s); 0 runs until optimality is proven

------------------------------- Reference --------------------------------
@article{tanaka2019exact,
  author = {Tanaka, S. and Voß, S.},
  title = {An exact algorithm for the block relocation problem with a stowage plan},
  journal = {European Journal of Operational Research},
  volume = {279},
  pages = {767--781},
  year = {2019},
  note = {Only containers above the target container selected for the next retrieval may be relocated. The upper bound is the Section 6.3 greedy heuristic.},
}
"""

from algorithms.ALGORITHM import Algorithm

from .search import solve


class IDBB(Algorithm):
    compatible_problems = ["CRP-Stow-R"]

    def main(self):
        moves, _proven = solve(
            self.problem.stacks,
            self.problem.max_tiers,
            self.problem.vessel_heights,
            lb_mode=self.parameter("lb_mode", "lbr", str),
            time_limit=self.parameter("time_limit", 0.0, float),
        )
        return self.problem.replay(moves)
