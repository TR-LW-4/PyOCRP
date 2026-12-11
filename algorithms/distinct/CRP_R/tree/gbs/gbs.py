"""
Greedy beam search for CRP-R
<2017> <tree> <restricted> <single-bay> <CRP-R>
beam_width --- 5 --- Nodes retained at each level
operator --- vrh --- Completion rule: vrh or sdh

------------------------------- Reference --------------------------------
@article{ting2017optimizing,
  author = {Ting, C.-J. and Wu, K.-C.},
  title = {Optimizing container relocation operations at container yards with beam search},
  journal = {Transportation Research Part E},
  volume = {103},
  pages = {17--31},
  year = {2017},
}
"""

from __future__ import annotations

from algorithms.ALGORITHM import Algorithm

from .search import search


class GBS(Algorithm):

    def main(self):
        moves = search(
            self.problem.stacks,
            self.problem.num_containers,
            self.problem.max_tiers,
            width=self.parameter("beam_width", 5, int),
            evaluator=self.parameter("operator", "vrh", str),
        )
        return self.problem.replay(
            (move.source[0], move.destination[0]) for move in moves if move.destination is not None
        )