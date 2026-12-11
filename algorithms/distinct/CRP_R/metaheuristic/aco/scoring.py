"""
Stack label and relocation score for the CRP-R ant colony.

------------------------------- Reference --------------------------------
@article{jovanovic2019efficient,
  author = {Jovanović, R. and Tuba, M. and Voß, S.},
  title = {An efficient ant colony optimization algorithm for the blocks relocation problem},
  journal = {European Journal of Operational Research},
  volume = {274},
  pages = {78--90},
  year = {2019},
}
"""

from __future__ import annotations

from typing import List


def dd_star(stack: List[int], n_total: int, index: int) -> int:
    if not stack:
        return n_total + index
    return min(stack)


def dif(container: int, earliest: int, n_total: int) -> int:
    if earliest > container:
        return earliest - container
    return 2 * n_total + 1 - earliest