"""
Reshuffle-index relocation rule.
<2010> <heuristic> <restricted> <single-bay> <CRP-OG-R>

------------------------------- Reference --------------------------------
@article{lee2010heuristic,
  author = {Lee, Y. and Lee, Y. J.},
  title = {A heuristic for retrieving containers from a yard},
  journal = {Computers and Operations Research},
  volume = {37},
  pages = {1139--1147},
  year = {2010},
}
"""

INF = 10 ** 18


def _locate(stacks, priority):
    best = None
    source = None
    for index, stack in enumerate(stacks):
        for container in stack:
            rank = priority(container)
            if best is None or rank < best:
                best = rank
                source = index
    if source is None or priority(stacks[source][-1]) == best:
        return None
    return source, priority(stacks[source][-1])


def choose_destination(stacks, max_tiers, priority=lambda container: container):
    found = _locate(stacks, priority)
    if found is None:
        return None
    source, blocker = found
    best = INF
    chosen = None
    for index, stack in enumerate(stacks):
        if index == source or len(stack) >= max_tiers:
            continue
        score = sum(1 for container in stack if priority(container) < blocker)
        if score < best:
            best = score
            chosen = index
    return chosen
