"""
------------------------------- Reference --------------------------------
@article{kim2006heuristic,
  author = {Kim, K.H. and Hong, G.P.},
  title = {A heuristic rule for relocating blocks},
  journal = {Computers & Operations Research},
  volume = {33},
  pages = {940--954},
  year = {2006},
  note = {Zhu et al. (2012) call this lower bound LB1.},
}
"""

from typing import Optional


def lb1(stacks, max_tiers) -> int:
    lower_bound = 0
    for stack in stacks:
        minimum_below: Optional[int] = None
        for priority in stack:
            if minimum_below is not None and priority > minimum_below:
                lower_bound += 1
            if minimum_below is None:
                minimum_below = priority
            else:
                minimum_below = min(minimum_below, priority)
    return lower_bound