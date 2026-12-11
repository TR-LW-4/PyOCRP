"""
Decreasing-sequence heuristic SmSEQ for CRP-U
<2018> <heuristic> <unrestricted> <single-bay> <CRP-U>
variant --- 2 --- Safe moves used when no decreasing sequence exists: 1 (SmSEQ-1) or 2 (SmSEQ-2)
condensation --- tricoire --- Post-processing of the solution: tricoire, jin, or none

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

from .heuristic import smseq
from .state import State


class SmSEQ(Algorithm):

    def main(self):
        variant = self.parameter("variant", 2, int)
        condensation = self.parameter("condensation", "tricoire", str).lower()
        state = State(self.problem.stacks, self.problem.max_tiers)
        ops = smseq(state, variant, condensation).ops
        return self.problem.replay([(s, d) for s, d in ops if s != d])
