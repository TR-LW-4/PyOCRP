"""
------------------------------- Reference --------------------------------
@article{unluyurt2012improved,
  author = {Ünlüyurt, T. and Aydın, C.},
  title = {Improved rehandling strategies for the container retrieval process},
  journal = {Journal of Advanced Transportation},
  volume = {46},
  pages = {378--393},
  year = {2012},
  note = {The destination rule is Difference1 as used by Bacci, Mattia and Ventura, Computers & Operations Research 103 (2019) 252–264.},
}
"""

from __future__ import annotations

from typing import Optional


def choose_destination(stacks, max_tiers) -> Optional[int]:
    """Destination of the current top blocker under Difference1."""
    priorities = [priority for stack in stacks for priority in stack]
    if not priorities:
        return None
    max_priority = max(priorities)
    target = min(priorities)
    source = next(index for index, stack in enumerate(stacks) if target in stack)
    if stacks[source][-1] == target:
        return None

    blocker = stacks[source][-1]
    best_top = -1
    best_good = smallest_top = max_priority * max_priority
    bad = good = smallest = -1
    for index, stack in enumerate(stacks):
        if index == source or len(stack) >= max_tiers:
            continue
        earliest = min(stack) if stack else max_priority + 1
        if earliest < blocker:
            top = stack[-1]
            if top < blocker and top > best_top:
                best_top = top
                bad = index
            if top < smallest_top:
                smallest_top = top
                smallest = index
        elif earliest < best_good:
            best_good = earliest
            good = index
    if good != -1:
        return good
    if bad != -1:
        return bad
    if smallest != -1:
        return smallest
    return None