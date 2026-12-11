"""
Kim and Hong branch-and-bound for CRP-R
<2006> <tree> <restricted> <single-bay> <CRP-R>

------------------------------- Reference --------------------------------
@article{kim2006heuristic,
  author = {Kim, K.H. and Hong, G.P.},
  title = {A heuristic rule for relocating blocks},
  journal = {Computers & Operations Research},
  volume = {33},
  pages = {940--954},
  year = {2006},
}
"""

from __future__ import annotations

from algorithms.ALGORITHM import Algorithm

from .search import search


class DFBB(Algorithm):

    def main(self):
        moves = search(
            self.problem.stacks,
            self.problem.max_tiers,
        )
        return self.problem.replay(
            (move.source[0], move.destination[0]) for move in moves if move.destination is not None
        )