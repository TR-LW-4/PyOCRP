"""
Bounded beam search for CRP-R
<2019> <tree> <restricted> <single-bay> <CRP-R>
time_limit --- 5.0 --- Time limit in seconds
operator --- chain_f --- Completion rule

------------------------------- Reference --------------------------------
@article{bacci2019bounded,
  author = {Bacci, T. and Mattia, S. and Ventura, P.},
  title = {The bounded beam search algorithm for the block relocation problem},
  journal = {Computers & Operations Research},
  volume = {103},
  pages = {252--264},
  year = {2019},
}
"""

from __future__ import annotations

import importlib

from algorithms.ALGORITHM import Algorithm

from .search import search


class BBS(Algorithm):

    def main(self):
        name = self.parameter("operator", "chain_f", str)
        module = importlib.import_module("algorithms.distinct.CRP_R.utility.operator." + name)
        choose_destination = module.choose_destination
        time_limit = self.parameter("time_limit", 5.0, float)
        moves = search(
            self.problem.stacks,
            self.problem.num_containers,
            self.problem.max_tiers,
            time_limit,
            choose_destination,
        )
        return self.problem.replay(
            (move.source[0], move.destination[0]) for move in moves if move.destination is not None
        )
