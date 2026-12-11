"""
Best-first branch-and-bound for CRP-R
<2015> <tree> <restricted> <single-bay> <CRP-R>
alpha --- 0 --- Maximum number of assignments kept at a node. 0 keeps every assignment.

------------------------------- Reference --------------------------------
@article{expositoizquierdo2015exact,
  author = {Expósito-Izquierdo, C. and Melián-Batista, B. and Moreno-Vega, J.M.},
  title = {An exact approach for the Blocks Relocation Problem},
  journal = {Expert Systems with Applications},
  volume = {42},
  pages = {6408--6422},
  year = {2015},
}
"""

from __future__ import annotations

from algorithms.ALGORITHM import Algorithm

from .search import search


class BFBB(Algorithm):

    def main(self):
        moves = search(
            self.problem.stacks,
            self.problem.num_containers,
            self.problem.max_tiers,
            alpha=self.parameter("alpha", 0, int),
        )
        return self.problem.replay(
            (move.source[0], move.destination[0]) for move in moves if move.destination is not None
        )