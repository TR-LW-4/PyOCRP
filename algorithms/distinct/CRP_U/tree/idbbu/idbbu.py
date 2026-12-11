"""
Iterative deepening branch and bound for CRP-U
<2023> <exact> <unrestricted> <single-bay> <CRP-U>
time_limit --- 0 --- Time limit (s); 0 runs until optimality is proven

------------------------------- Reference --------------------------------
@article{jin2023exact,
  author = {Jin, B. and Tanaka, S.},
  title = {An exact algorithm for the unrestricted container relocation problem with new lower bounds and dominance rules},
  journal = {European Journal of Operational Research},
  volume = {304},
  pages = {494--514},
  year = {2023},
  note = {The lower bound is LB-TS (utility/lb/lb5_u.py); the upper bounds are the JZW and SM-2 rules (utility/operator/jzw.py and utility/operator/sm2.py).},
}
"""

from algorithms.ALGORITHM import Algorithm

from .search import IDBBSearch


class IDBBU(Algorithm):

    def main(self):
        time_limit = self.parameter("time_limit", 0.0, float)
        search = IDBBSearch(self.problem.stacks, self.problem.max_tiers, time_limit)
        relocations = search.run()
        if relocations is None:
            raise ValueError("IDBBU found no feasible solution")
        return self.problem.replay([(s, d) for _, s, d in relocations])
