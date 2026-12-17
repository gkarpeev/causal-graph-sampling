"""Proposals of the MH samplers and searches in experiments 2 and 3.

One place builds them, so that a proposal of the same name is the same
in both experiments.
"""

from graphmh import Proposal

from .moves import DagProposal, LocallyBalancedProposal, informed_move_weights

# The proposal of laboratory 3: a present edge is offered for change with
# weight floor + u; over all directed graphs its moves were to add, delete
# or replace one edge by another, the last with this probability.
LAB3_FLOOR = 0.1
LAB3_SWAP = 0.3
PROPOSALS = (
    "uniform",
    "lab 3 informed",
    "lab 3 informed, reversal 1",
    "locally balanced",
    "flip and swap",
)
# The proposals that read the instability u of the present edges.
INFORMED = ("lab 3 informed", "lab 3 informed, reversal 1")


def refuse_without_stability(criterion, named):
    """An error if a proposal of ``named``, (method, proposal) pairs,
    reads the instability of the edges while ``criterion`` has no term
    W: the scorer would compute u for the proposal alone, work that the
    criterion does not need, so the method would not be the one whose
    moves follow the term it minimises."""
    if criterion.options.stability_weight > 0:
        return
    reading = [name for name, proposal in named if proposal in INFORMED]
    if reading:
        raise ValueError(
            f"{', '.join(reading)} read the instability of the edges, and "
            f"{criterion.name} has no term W"
        )


def make_proposal(name, space, scorer, tracker, temperature):
    """The proposal ``name`` for one run.

    The informed proposals of laboratory 3 read the instability of the
    present edges from ``scorer``; "reversal 1" gives every reversal the
    weight 1 instead of the weight of deleting the edge. The locally
    balanced proposal weighs the neighbours by the target at
    ``temperature`` and evaluates them through ``tracker``, the Tracker of
    the run, so that they count among the evaluated graphs. "flip and
    swap" moves over all directed graphs.
    """
    if name == "uniform":
        return DagProposal(space)
    if name in INFORMED:
        reversal = 1.0 if name.endswith("reversal 1") else None
        return DagProposal(
            space,
            informed_move_weights(
                space,
                instability=scorer.instability,
                floor=LAB3_FLOOR,
                reversal_weight=reversal,
            ),
        )
    if name == "locally balanced":
        return LocallyBalancedProposal(space, tracker, temperature)
    if name == "flip and swap":
        return Proposal(swap_probability=LAB3_SWAP)
    raise ValueError(f"No proposal {name!r}; known: {', '.join(PROPOSALS)}")
