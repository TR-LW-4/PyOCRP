"""
Group ENAR heuristic for CRP-D-R
<2006> <heuristic> <restricted> <single-bay> <CRP-D-R>

------------------------------- Reference --------------------------------
@article{kim2006heuristic,
  author = {Kim, K.H. and Hong, G.P.},
  title = {A heuristic rule for relocating blocks},
  journal = {Computers & Operations Research},
  volume = {33},
  pages = {940--954},
  year = {2006},
  note = {Sections 3.2 and 3.3.2. Each stack contributes its uppermost block of the current group. Blocks above that block are relocated from the top down, and the plan with the smallest R[a] is carried out.},
}
"""

from algorithms.ALGORITHM import Algorithm

from .relocations import relocations


class ENAR(Algorithm):

    def main(self):
        moves = relocations(self.problem.stacks, self.problem.max_tiers)
        return self.problem.replay(moves)
