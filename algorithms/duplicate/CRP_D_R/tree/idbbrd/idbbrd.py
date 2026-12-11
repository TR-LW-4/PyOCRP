"""
Iterative deepening branch-and-bound for CRP-D-R
<2016> <exact> <restricted> <single-bay> <CRP-D-R>
time_limit --- 0 --- Time limit (s); 0 runs until optimality is proven

------------------------------- Reference --------------------------------
@article{tanaka2016faster,
  author = {Tanaka, S. and Takii, K.},
  title = {A faster branch-and-bound algorithm for the block relocation problem},
  journal = {IEEE Transactions on Automation Science and Engineering},
  volume = {13},
  pages = {181--190},
  year = {2016},
}
"""

from algorithms.ALGORITHM import Algorithm

from .search import run


class IDBBRD(Algorithm):

    def main(self):
        time_limit = self.parameter("time_limit", 0.0, float)
        return self.problem.replay(run(self.problem.stacks, self.problem.max_tiers, time_limit))
