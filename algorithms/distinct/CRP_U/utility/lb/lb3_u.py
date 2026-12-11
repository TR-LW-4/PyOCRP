"""
LB3 lower bound for CRP-U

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

from algorithms.distinct.CRP_U.utility.lb.lb1_u import lb1_u


def lb3_u(stacks, max_tiers) -> int:
    lower_bound = lb1_u(stacks, max_tiers)
    priorities = [priority for stack in stacks for priority in stack]
    if not priorities:
        return lower_bound
    target = min(priorities)
    lows = [min(stack) if stack else max(priorities) + 1 for stack in stacks]
    shortest = min(len(stack) for stack in stacks)
    level = 0
    while level < shortest:
        max_low = max(min(stack[:len(stack) - level]) for stack in stacks)
        min_top = max(priorities) + 1
        for stack, low in zip(stacks, lows):
            top = stack[len(stack) - 1 - level]
            if top == target:
                min_top = target
                break
            if low < top < min_top:
                min_top = top
        if min_top <= max_low:
            break
        level += 1
    return lower_bound + level
