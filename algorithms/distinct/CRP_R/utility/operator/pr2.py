"""
------------------------------- Reference --------------------------------
@article{zhu2012iterative,
  author = {Zhu, W. and Qin, H. and Lim, A. and Zhang, H.},
  title = {Iterative deepening A* algorithms for the container relocation problem},
  journal = {IEEE Transactions on Automation Science and Engineering},
  volume = {9},
  pages = {710--722},
  year = {2012},
  note = {Zhu et al. (2012) call this probe heuristic PR2.},
}
"""

from typing import Optional


def choose_destination(stacks, max_tiers) -> Optional[int]:
    priorities = [priority for stack in stacks for priority in stack]
    if not priorities:
        return None

    target = min(priorities)
    source = next(index for index, stack in enumerate(stacks) if target in stack)
    if stacks[source][-1] == target:
        return None

    candidates = [
        index for index, stack in enumerate(stacks)
        if index != source and len(stack) < max_tiers
    ]
    if not candidates:
        return None

    max_priority = max(priorities)

    def earliest(index):
        stack = stacks[index]
        return min(stack) if stack else max_priority + 1

    return min(candidates, key=lambda index: (-earliest(index), index))
