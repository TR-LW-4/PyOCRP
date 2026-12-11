"""
Depth-first branch and bound for CRP-U
<2018> <exact> <unrestricted> <single-bay> <CRP-U>
lb --- 2 --- Lower bound used to prune nodes: 1 (LB1), 2 (LB2), or 3 (LB3)
loop --- false --- Raise the target one relocation at a time, starting from LB3
ub_width --- 500 --- Width of the rake search that gives the initial upper bound
time_limit --- 0 --- Time limit (s); 0 runs until optimality is proven

------------------------------- Reference --------------------------------
@article{tricoire2018new,
  author = {Tricoire, F. and Scagnetti, J. and Beham, A.},
  title = {New insights on the block relocation problem},
  journal = {Computers & Operations Research},
  volume = {89},
  pages = {127--139},
  year = {2018},
  note = {The initial upper bound is the rake search of the same paper, imported from metaheuristic/rake/search.py.},
}
"""

from algorithms.ALGORITHM import Algorithm

from .search import dfbb


class DFBBU(Algorithm):

    def main(self):
        lb = self.parameter("lb", 2, int)
        loop = self.parameter("loop", "false", str).lower() in ("1", "true", "yes")
        ub_width = self.parameter("ub_width", 500, int)
        time_limit = self.parameter("time_limit", 0.0, float)
        ops = dfbb(self.problem.stacks, self.problem.max_tiers, lb, loop, ub_width, time_limit)
        return self.problem.replay([(s, d) for s, d in ops if s != d])
