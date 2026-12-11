"""
LB2 lower bound for CRP-D-U
<2012> <metaheuristic> <unrestricted> <single-bay> <CRP-D-U>

------------------------------- Reference --------------------------------
@article{forster2012tree,
  author = {Forster, F. and Bortfeldt, A.},
  title = {A tree search procedure for the container relocation problem},
  journal = {Computers & Operations Research},
  volume = {39},
  pages = {299--309},
  year = {2012},
}
"""

from algorithms.duplicate.CRP_D_U.utility.lb.lb1 import lb1


def lb2(stacks, max_tiers) -> int:
    state = _retrieve(stacks)
    lower_bound = lb1(state, max_tiers)
    if not all(state):
        return lower_bound
    min_top = max(priority for stack in state for priority in stack) + 1
    max_low = 0
    for stack in state:
        low = min(stack)
        if low < stack[-1] < min_top:
            min_top = stack[-1]
        max_low = max(max_low, low)
    return lower_bound + 1 if min_top > max_low else lower_bound


def _retrieve(stacks):
    state = [list(stack) for stack in stacks]
    while any(state):
        target = min(min(stack) for stack in state if stack)
        source = next((stack for stack in state if stack and stack[-1] == target), None)
        if source is None:
            break
        source.pop()
    return state
