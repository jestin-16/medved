"""Graph validation and path-based scoring for branching simulations."""

from collections import deque
from dataclasses import dataclass, field


@dataclass
class SimulationValidationResult:
    valid: bool
    max_score: int
    start_step_id: int | None
    step_count: int
    choice_count: int
    reachable_step_ids: set[int] = field(default_factory=set)
    unreachable_step_ids: list[int] = field(default_factory=list)
    terminal_step_ids: set[int] = field(default_factory=set)
    reachable_terminal_ids: set[int] = field(default_factory=set)
    cycle_step_ids: list[int] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def has_errors(self):
        return bool(self.errors)


def _format_step(step):
    return f"Step {step.step_order}: {step.title}"


def validate_and_score_simulation(sim, steps=None):
    """Validate a simulation graph and compute the exact max achievable score.

    Scores are computed strictly across valid directed paths from the starting step
    to reachable terminal outcome steps. Unreachable steps and mutually exclusive
    branches are never double-counted.
    """
    if steps is None:
        steps = list(
            sim.steps.prefetch_related("choices__next_step").order_by(
                "step_order", "pk"
            )
        )
    else:
        steps = sorted(steps, key=lambda s: (s.step_order, s.pk or 0))

    errors: list[str] = []
    warnings: list[str] = []

    if not steps:
        errors.append("Add at least one starting step and one terminal outcome step.")
        return SimulationValidationResult(
            valid=False,
            max_score=0,
            start_step_id=None,
            step_count=0,
            choice_count=0,
            errors=errors,
        )

    step_map = {s.pk: s for s in steps}
    choices_by_step: dict[int, list] = {}
    total_choices = 0
    invalid_dest_choices = []
    missing_dest_choices = []

    for s in steps:
        step_choices = list(s.choices.all())
        choices_by_step[s.pk] = step_choices
        total_choices += len(step_choices)
        if s.is_terminal and step_choices:
            warnings.append(
                f"{_format_step(s)} is marked as an outcome step but still has {len(step_choices)} choice(s) that will not be shown."
            )
        for c in step_choices:
            if c.next_step_id is None:
                if not s.is_terminal:
                    missing_dest_choices.append((s, c))
            elif c.next_step_id not in step_map:
                invalid_dest_choices.append((s, c))

    terminal_ids = {s.pk for s in steps if s.is_terminal}
    start_step = next((s for s in steps if not s.is_terminal), None)

    if start_step is None:
        errors.append(
            "Simulation needs a non-terminal starting step before its outcome step."
        )
        return SimulationValidationResult(
            valid=False,
            max_score=0,
            start_step_id=None,
            step_count=len(steps),
            choice_count=total_choices,
            terminal_step_ids=terminal_ids,
            errors=errors,
            warnings=warnings,
        )

    # Encourage starting step to have the lowest step_order
    if steps[0].is_terminal:
        errors.append(
            f"The first ordered step ({_format_step(steps[0])}) is marked as an outcome step. "
            "Move a non-terminal starting step to the lowest step order."
        )
        start_step = steps[0]

    for s, c in invalid_dest_choices:
        errors.append(
            f"{_format_step(s)} choice “{c.label}” points to a step outside this simulation."
        )
    for s, c in missing_dest_choices:
        errors.append(
            f"{_format_step(s)} choice “{c.label}” is missing a destination step."
        )

    # Reachability BFS from the starting step (only along valid in-simulation edges)
    reachable: set[int] = set()
    if not steps[0].is_terminal:
        queue = deque([start_step.pk])
        reachable.add(start_step.pk)
        while queue:
            cur_id = queue.popleft()
            cur = step_map[cur_id]
            if cur.is_terminal:
                continue
            for c in choices_by_step[cur_id]:
                nxt = c.next_step_id
                if nxt is not None and nxt in step_map and nxt not in reachable:
                    reachable.add(nxt)
                    queue.append(nxt)
    else:
        reachable.add(start_step.pk)

    unreachable_ids = [s.pk for s in steps if s.pk not in reachable]
    for uid in unreachable_ids:
        errors.append(
            f"{_format_step(step_map[uid])} is unreachable from the starting step and excluded from scoring."
        )

    reachable_terminals = reachable & terminal_ids
    if not terminal_ids:
        errors.append(
            "Simulation requires at least one outcome step (mark an ending step as terminal)."
        )
    elif not reachable_terminals:
        errors.append(
            "No terminal outcome step is reachable from the starting step."
        )

    # Missing choices on reachable non-terminal steps
    for rid in sorted(reachable, key=lambda i: (step_map[i].step_order, i)):
        st = step_map[rid]
        if not st.is_terminal and not choices_by_step[rid]:
            errors.append(
                f"{_format_step(st)} has no branching choices configured."
            )

    # Cycle detection (3-color DFS across all steps so latent cycles are also caught)
    WHITE, GRAY, BLACK = 0, 1, 2
    color = {s.pk: WHITE for s in steps}
    cycle_nodes: set[int] = set()
    stack: list[int] = []

    def dfs_cycle(node_id):
        color[node_id] = GRAY
        stack.append(node_id)
        node = step_map[node_id]
        if not node.is_terminal:
            for c in choices_by_step[node_id]:
                nxt = c.next_step_id
                if nxt is None or nxt not in step_map:
                    continue
                if color[nxt] == GRAY:
                    idx = stack.index(nxt)
                    cycle_nodes.update(stack[idx:])
                elif color[nxt] == WHITE:
                    dfs_cycle(nxt)
        stack.pop()
        color[node_id] = BLACK

    ordered_ids = [start_step.pk] + [s.pk for s in steps if s.pk != start_step.pk]
    for nid in ordered_ids:
        if color[nid] == WHITE:
            dfs_cycle(nid)

    cycle_step_ids = [s.pk for s in steps if s.pk in cycle_nodes]
    if cycle_step_ids:
        names = ", ".join(_format_step(step_map[i]) for i in cycle_step_ids)
        errors.append(f"Circular branch detected involving: {names}.")

    # Exact reverse reachability: which reachable nodes can reach a terminal outcome?
    reverse_adj: dict[int, list[int]] = {s.pk: [] for s in steps}
    for s in steps:
        if s.is_terminal:
            continue
        for c in choices_by_step[s.pk]:
            if c.next_step_id in step_map:
                reverse_adj[c.next_step_id].append(s.pk)

    can_finish: set[int] = set(reachable_terminals)
    rq = deque(reachable_terminals)
    while rq:
        cur = rq.popleft()
        for prev_id in reverse_adj[cur]:
            if prev_id in reachable and prev_id not in can_finish:
                can_finish.add(prev_id)
                rq.append(prev_id)

    for rid in sorted(reachable, key=lambda i: (step_map[i].step_order, i)):
        if rid not in can_finish and not step_map[rid].is_terminal:
            # Avoid noisy redundant message if already flagged for missing choices/cycle
            if choices_by_step[rid] and rid not in cycle_nodes:
                errors.append(
                    f"{_format_step(step_map[rid])} has no valid path to a terminal outcome."
                )

    # Exact max achievable score over valid acyclic paths from start_step to a terminal outcome.
    # For drafts with cycles or dangling edges, cycle edges are skipped safely so scoring never loops.
    memo: dict[int, int] = {}

    def best_from(node_id, active_path: frozenset[int]) -> int | None:
        node = step_map[node_id]
        if node.is_terminal:
            return 0
        if node_id in memo and not (cycle_nodes & reachable):
            return memo[node_id]
        best = None
        for c in choices_by_step[node_id]:
            nxt = c.next_step_id
            if nxt is None or nxt not in step_map:
                # Only allow legacy null-destination scoring when the whole graph has no terminals
                if nxt is None and not reachable_terminals:
                    cand = c.points
                    best = cand if best is None else max(best, cand)
                continue
            if nxt in active_path:
                continue
            sub = best_from(nxt, active_path | {nxt})
            if sub is None:
                continue
            cand = c.points + sub
            best = cand if best is None else max(best, cand)
        if not (cycle_nodes & reachable) and best is not None:
            memo[node_id] = best
        return best

    max_score = 0
    if start_step.pk in reachable and not steps[0].is_terminal:
        computed = best_from(start_step.pk, frozenset({start_step.pk}))
        if computed is not None:
            max_score = computed

    return SimulationValidationResult(
        valid=not errors,
        max_score=max_score,
        start_step_id=start_step.pk if not steps[0].is_terminal else None,
        step_count=len(steps),
        choice_count=total_choices,
        reachable_step_ids=reachable,
        unreachable_step_ids=unreachable_ids,
        terminal_step_ids=terminal_ids,
        reachable_terminal_ids=reachable_terminals,
        cycle_step_ids=cycle_step_ids,
        errors=errors,
        warnings=warnings,
    )


def compute_simulation_max_score(sim, steps=None) -> int:
    """Return the exact maximum achievable score across valid paths."""
    return validate_and_score_simulation(sim, steps=steps).max_score
