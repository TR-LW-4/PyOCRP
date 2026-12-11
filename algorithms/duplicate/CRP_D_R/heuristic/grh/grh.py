"""
Group relocation heuristic for CRP-D-R
<2019> <heuristic> <restricted> <single-bay> <CRP-D-R>
rule --- h1 --- Relocation rule --- h1, h2, h3, h4, h5

------------------------------- Reference --------------------------------
@article{zeng2019integrated,
  author = {Zeng, Q. and Feng, Y. and Yang, Z.},
  title = {Integrated optimization of pickup sequence and container rehandling based on partial truck arrival information},
  journal = {Computers & Industrial Engineering},
  volume = {127},
  pages = {366--382},
  year = {2019},
  note = {The chosen rule relocates containers above the current group.},
}
"""

from algorithms.ALGORITHM import Algorithm

from .rules import h1, h2, h3, h4, h5


_RULES = {"h1": h1, "h2": h2, "h3": h3, "h4": h4, "h5": h5}


class GRH(Algorithm):

    def main(self):
        name = self.parameter("rule", "h1", str)
        rule = _RULES.get(name)
        if rule is None:
            raise ValueError(f"unknown GRH rule {name}")
        moves = rule(self.problem.stacks, self.problem.max_tiers)
        return self.problem.replay(moves)
