"""
------------------------------- Reference --------------------------------
@article{kim2006heuristic,
  author = {Kim, K.H. and Hong, G.P.},
  title = {A heuristic rule for relocating blocks},
  journal = {Computers & Operations Research},
  volume = {33},
  pages = {940--954},
  year = {2006},
  note = {Tricoire et al. (2018) call this lower bound LB1: the number of containers that sit above a container with a smaller priority.},
}
"""


def lb1_u(stacks, max_tiers) -> int:
    lower_bound = 0
    for stack in stacks:
        minimum_below = None
        for priority in stack:
            if minimum_below is not None and priority > minimum_below:
                lower_bound += 1
            if minimum_below is None or priority < minimum_below:
                minimum_below = priority
    return lower_bound
