"""
Rake search for CRP-U
<2018> <metaheuristic> <unrestricted> <single-bay> <CRP-U>
width --- 500 --- Partial solutions grown breadth first before FastMeta finishes each one

This folder contains three algorithms: RakeSearch (rake.py), Pilot (pilot.py),
SmSEQ (smseq.py). Shared code: heuristic.py, search.py, state.py.

------------------------------- Reference --------------------------------
@article{tricoire2018new,
  author = {Tricoire, F. and Scagnetti, J. and Beham, A.},
  title = {New insights on the block relocation problem},
  journal = {Computers & Operations Research},
  volume = {89},
  pages = {127--139},
  year = {2018},
}
"""

from algorithms.ALGORITHM import Algorithm

from .search import rake_search
from .state import State


class RakeSearch(Algorithm):

    def main(self):
        width = self.parameter("width", 500, int)
        state = State(self.problem.stacks, self.problem.max_tiers)
        ops = rake_search(state, width).ops
        return self.problem.replay([(s, d) for s, d in ops if s != d])
