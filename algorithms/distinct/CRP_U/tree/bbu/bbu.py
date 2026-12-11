"""
Branch and bound for CRP-U
<2018> <exact> <unrestricted> <single-bay> <CRP-U>
lb --- 4 --- Lower bound from the LB folder: 1 (LB1), 2 (LB2), or 4 (LB-N, as in the paper)
time_limit --- 0 --- Time limit (s); 0 runs until optimality is proven

------------------------------- Reference --------------------------------
@article{tanaka2018exact,
  author = {Tanaka, S. and Mizuno, F.},
  title = {An exact algorithm for the unrestricted block relocation problem},
  journal = {Computers & Operations Research},
  volume = {95},
  pages = {12--31},
  year = {2018},
  note = {The upper bound is the TM rule of the same paper (utility/operator/tm.py).},
}
"""

from algorithms.ALGORITHM import Algorithm

from .search import BBSearch


class BBU(Algorithm):

    def main(self):
        lb = self.parameter("lb", 4, int)
        time_limit = self.parameter("time_limit", 0.0, float)
        search = BBSearch(self.problem.stacks, self.problem.max_tiers, lb, time_limit)
        relocations = search.run()
        return self.problem.replay([(s, d) for s, d, _ in relocations])
