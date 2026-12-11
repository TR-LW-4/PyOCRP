"""
Greedy look-ahead heuristic for CRP-U
<2015> <metaheuristic> <unrestricted> <single-bay> <CRP-U>
D --- 3 --- Look-ahead depth

------------------------------- Reference --------------------------------
@article{jin2015solving,
  author = {Jin, B. and Zhu, W. and Lim, A.},
  title = {Solving the container relocation problem by an improved greedy look-ahead heuristic},
  journal = {European Journal of Operational Research},
  volume = {240},
  pages = {837--847},
  year = {2015},
}
"""

from algorithms.ALGORITHM import Algorithm
from algorithms.distinct.CRP_U.utility.lb.lb2_u import lb2_u

from .lookahead import Lookahead, retrieve


class GLAH(Algorithm):

    def main(self):
        depth = self.parameter("D", 3, int)
        stacks = [list(stack) for stack in self.problem.stacks]
        max_tiers = self.problem.max_tiers
        search = Lookahead(stacks, max_tiers, depth)
        steps, _ = search.rollout(stacks)
        if steps is not None:
            search.update(list(steps))
        state = [list(stack) for stack in stacks]
        retrieve(state, search.path)
        while any(state):
            if lb2_u(state, max_tiers) + search.relocations >= search.best_count:
                break
            move = search.most_promising(state)
            if move is None:
                break
            source, destination = move
            state[destination].append(state[source].pop())
            search.path.append(move)
            search.relocations += 1
            retrieve(state, search.path)
        if search.best is None:
            raise ValueError("GLAH found no feasible solution")
        return self.problem.replay([(s, d) for s, d in search.best if d is not None])
