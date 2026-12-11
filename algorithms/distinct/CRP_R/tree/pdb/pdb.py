"""
Pattern database search for CRP-R
<2016> <tree> <restricted> <single-bay> <CRP-R>
cache_level --- 15 --- Node caching depth n (CC_n)
pdb_depth --- 0 --- Pattern database size k in containers (PDB_k)
max_cache_size --- 20000000 --- Maximum cached abstract states (Pmax_size)
time_limit --- 0 --- Time limit in seconds. 0 runs until optimal.

------------------------------- Reference --------------------------------
@article{ku2016abstraction,
  author = {Ku, D. and Arthanari, T.S.},
  title = {On the abstraction method for the container relocation problem},
  journal = {Computers & Operations Research},
  volume = {68},
  pages = {110--122},
  year = {2016},
  note = {Initial upper bound: best of the PR1–PR4 probe heuristics of Zhu et al. (2012).},
}
"""

from __future__ import annotations

from algorithms.ALGORITHM import Algorithm

from .levels import load_pdb
from .search import search


class PDB(Algorithm):

    def main(self):
        levels = load_pdb(
            self.parameter("pdb_depth", 0, int),
            len(self.problem.stacks),
            self.problem.max_tiers,
        )
        raw, _cost = search(
            self.problem.stacks,
            self.problem.max_tiers,
            levels,
            cache_level=self.parameter("cache_level", 15, int),
            max_cache_size=self.parameter("max_cache_size", 20000000, int),
            time_limit=self.parameter("time_limit", 0.0, float),
        )
        return self.problem.replay(
            (source, destination) for _, source, destination in raw if destination is not None
        )
