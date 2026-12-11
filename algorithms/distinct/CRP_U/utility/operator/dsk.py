"""
DSK relocation rule for CRP-U

------------------------------- Reference --------------------------------
@article{expositoizquierdo2014domain,
  author = {Expósito-Izquierdo, C. and Melián-Batista, B. and Moreno-Vega, J.M.},
  title = {A domain-specific knowledge-based heuristic for the Blocks Relocation Problem},
  journal = {Applied Soft Computing},
  volume = {14},
  pages = {1--20},
  year = {2014},
}
"""

from typing import Optional, Tuple


def choose_move(stacks, max_tiers) -> Optional[Tuple[int, int]]:
    """Return ``(source, destination)`` for the blocker above the current target."""
    priorities = [priority for stack in stacks for priority in stack]
    if not priorities:
        return None
    target = min(priorities)
    source = next(index for index, stack in enumerate(stacks) if target in stack)
    if stacks[source][-1] == target:
        return None
    blocker = stacks[source][-1]
    candidates = [
        index for index, stack in enumerate(stacks)
        if index != source and len(stack) < max_tiers
    ]
    if not candidates:
        return None

    def score(index) -> Tuple[int, float, int]:
        stack = stacks[index]
        blocked = sum(1 for priority in stack if priority < blocker)
        earliest = min(stack) if stack else float("inf")
        return blocked, -earliest, index

    return source, min(candidates, key=score)
