"""
Pilot method for CRP-U
<2018> <metaheuristic> <unrestricted> <single-bay> <CRP-U>
width --- 10 --- Best candidates kept per iteration
hub_width --- 2 --- Width of the rake search that scores each candidate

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

from .search import pilot
from .state import State


class Pilot(Algorithm):

    def main(self):
        width = self.parameter("width", 10, int)
        hub_width = self.parameter("hub_width", 2, int)
        state = State(self.problem.stacks, self.problem.max_tiers)
        ops = pilot(state, width, hub_width).ops
        return self.problem.replay([(s, d) for s, d in ops if s != d])
