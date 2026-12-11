"""
Iterative deepening A* for CRP-R
<2012> <tree> <restricted> <single-bay> <CRP-R>
lb_mode --- lb3 --- Lower bound: lb1, lb2, or lb3
probe_mode --- pr4 --- Probe heuristic: pr1, pr2, pr3, or pr4

------------------------------- Reference --------------------------------
@article{zhu2012iterative,
  author = {Zhu, W. and Qin, H. and Lim, A. and Zhang, H.},
  title = {Iterative deepening A* algorithms for the container relocation problem},
  journal = {IEEE Transactions on Automation Science and Engineering},
  volume = {9},
  pages = {710--722},
  year = {2012},
}
"""

from __future__ import annotations

from algorithms.ALGORITHM import Algorithm

from .search import search


class IDA(Algorithm):

    def main(self):
        raw, _cost = search(
            self.problem.stacks,
            self.problem.max_tiers,
            lb_mode=self.parameter("lb_mode", "lb3", str),
            probe_mode=self.parameter("probe_mode", "pr4", str),
        )
        return self.problem.replay(
            (source, destination) for _, source, destination in raw if destination is not None
        )