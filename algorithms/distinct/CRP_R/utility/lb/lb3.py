"""
------------------------------- Reference --------------------------------
@article{zhu2012iterative,
  author = {Zhu, W. and Qin, H. and Lim, A. and Zhang, H.},
  title = {Iterative deepening A* algorithms for the container relocation problem},
  journal = {IEEE Transactions on Automation Science and Engineering},
  volume = {9},
  pages = {710--722},
  year = {2012},
  note = {LB3 is LB1 plus unavoidable extra moves for every stack's next container.},
}
"""

from algorithms.distinct.CRP_R.utility.lb.lb1 import lb1
from algorithms.distinct.CRP_R.utility.lb.lb2 import _has_safe_stack


def lb3(stacks, max_tiers) -> int:
    lower_bound = lb1(stacks, max_tiers)
    for source, stack in enumerate(stacks):
        if not stack:
            continue
        target = min(stack)
        tier = stack.index(target)
        blockers = stack[tier + 1:]
        if not blockers:
            continue
        reduced = []
        for current in stacks:
            cut = len(current)
            for slot, priority in enumerate(current):
                if priority < target:
                    cut = slot
                    break
            reduced.append(current[:cut])
        for priority in blockers:
            if not _has_safe_stack(reduced, max_tiers, source, priority):
                lower_bound += 1
    return lower_bound