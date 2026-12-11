"""
Gre-N relocation rule for CRP-U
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

from typing import Optional, Tuple

from .grec import candidates


def choose_move(stacks, max_tiers) -> Optional[Tuple[int, int]]:
    options = candidates(stacks, max_tiers, extended=False)
    if not options:
        return None
    source, destination, _ = min(options, key=lambda option: option[2])
    return source, destination
