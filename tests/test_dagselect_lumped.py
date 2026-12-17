"""Lumped-element networks: physics of the simulation, the SCM of the
recorded rows, regimes, admissible edges and random layouts."""

from dataclasses import replace

import numpy as np
import pytest

from dagselect import (
    DagScorer,
    Element,
    Layout,
    LumpedSystem,
    ScoreOptions,
    descendants,
    describe_layout,
    is_acyclic,
    lumped_dataset,
    lumped_drive,
    random_lumped,
    simulate_lumped,
)
from dagselect.lumped import (
    ACCELERATION,
    ALL,
    DAMPER,
    ELECTRICAL,
    ELEMENT,
    LAYERED,
    MECHANICAL,
    MIN_DECAY_RATE,
    NET,
    RANGES,
    SPRING,
    STATE,
)

DOMAINS = (MECHANICAL, ELECTRICAL)
# Layer of a variable by the letters of its name, in both readings.
LAYER_OF = {
    "q": STATE, "v": STATE, "f": STATE, "i": STATE, "e": STATE,
    "s": ELEMENT, "d": ELEMENT, "uC": ELEMENT, "uR": ELEMENT,
    "F": NET, "uL": NET,
    "a": ACCELERATION, "di": ACCELERATION,
}  # fmt: skip


def two_bodies(**settings):
    """Every element of a chain of two bodies, the drive on body 1. Rows
    are 5 time units apart, about one relaxation time of this system."""
    elements = (
        Element(SPRING, (0,)),
        Element(SPRING, (0, 1)),
        Element(SPRING, (1,)),
        Element(DAMPER, (0,)),
        Element(DAMPER, (0, 1)),
        Element(DAMPER, (1,)),
    )
    settings = dict(spacing=250) | settings
    return LumpedSystem(
        Layout(2, elements, driven=0),
        masses=[1.0, 1.5],
        coefficients=[1.0, 0.8, 1.2, 0.4, 0.3, 0.5],
        **settings,
    )


def node_index(system):
    return {name: node for node, name in enumerate(system.names)}


def fit(rows, node, parents):
    """Least squares of one column on others with an intercept: slopes,
    their standard errors and the residuals."""
    parents = list(parents)
    design = np.column_stack([rows[:, parents], np.ones(len(rows))])
    coefficients, *_ = np.linalg.lstsq(design, rows[:, node], rcond=None)
    residual = rows[:, node] - design @ coefficients
    variance = residual @ residual / (len(rows) - design.shape[1])
    errors = np.sqrt(np.diag(variance * np.linalg.inv(design.T @ design)))
    return coefficients[: len(parents)], errors[: len(parents)], residual


def textbook_matrices(system):
    """Stiffness K and damping C assembled from the energy of every
    element: k g g' with g = e_i for an element to the wall and
    g = e_i - e_j between bodies i and j; F = -K q - C v."""
    count = system.body_count
    stiffness, damping = np.zeros((count, count)), np.zeros((count, count))
    for element, value in zip(system.layout.elements, system.coefficients):
        direction = np.zeros(count)
        direction[element.bodies[0]] = 1.0
        if element.is_coupling:
            direction[element.bodies[1]] = -1.0
        target = stiffness if element.kind == SPRING else damping
        target += value * np.outer(direction, direction)
    return stiffness, damping


@pytest.mark.parametrize("domain", DOMAINS)
def test_noise_free_rows_satisfy_the_structural_equations_exactly(domain):
    generator = np.random.default_rng(1)
    for count in (1, 2, 3):
        system = random_lumped(count, generator, domain=domain)
        rows = simulate_lumped(
            system, 200, np.zeros(system.node_count), generator
        )
        children = system.layers > STATE
        gap = np.abs(rows - rows @ system.weights).max(axis=0)
        scale = rows.std(axis=0)
        np.testing.assert_array_less(gap[children], 1e-12 * scale[children])
        assert not system.adjacency[:, ~children].any()


@pytest.mark.parametrize("domain", DOMAINS)
def test_regression_on_the_true_parents_recovers_the_true_weights(domain):
    generator = np.random.default_rng(2)
    for count in (1, 2, 2, 3):
        system = random_lumped(count, generator, domain=domain)
        dataset = lumped_dataset(
            system,
            generator,
            observational=800,
            targets=(),
            standardise=False,
            known_noise=True,
        )
        rows = dataset.regimes[0].samples
        roots = np.flatnonzero(system.layers == STATE)
        for node in np.flatnonzero(system.layers > STATE):
            parents = np.flatnonzero(dataset.true_adjacency[:, node])
            fitted, errors, residual = fit(rows, node, parents)
            # Five standard errors: about 1e-6 per coefficient by chance.
            np.testing.assert_array_less(
                np.abs(fitted - dataset.true_weights[parents, node]),
                5 * errors,
            )
            spread = residual.std(ddof=len(parents) + 1)
            # About four standard errors of a deviation from 800 rows.
            assert spread == pytest.approx(dataset.noise_std[node], rel=0.1)
            # The noise is drawn after the state is fixed: a correlation
            # with the state is only sampling noise of size 1 / sqrt(m).
            correlation = [
                np.corrcoef(residual, rows[:, root])[0, 1] for root in roots
            ]
            assert np.max(np.abs(correlation)) < 4.5 / np.sqrt(len(rows))


def test_recorded_net_force_drives_the_motion_and_sensor_noise_does_not():
    system = two_bodies(spacing=1)
    index = node_index(system)
    noise = np.where(system.layers > STATE, 0.1, 0.0)
    rows = simulate_lumped(system, 2000, noise, np.random.default_rng(3))
    position = rows[:, [index["q1"], index["q2"]]]
    velocity = rows[:, [index["v1"], index["v2"]]]
    net = rows[:, [index["F1"], index["F2"]]]
    acceleration = rows[:, [index["a1"], index["a2"]]]
    step = system.time_step
    # Semi-implicit Euler with the recorded net force, noise included:
    # v' = v + dt F / m, q' = q + dt v'.
    np.testing.assert_allclose(
        np.diff(velocity, axis=0),
        step * net[:-1] / system.masses,
        rtol=0,
        atol=1e-12,
    )
    np.testing.assert_allclose(
        np.diff(position, axis=0), step * velocity[1:], rtol=0, atol=1e-12
    )
    # The accelerometer error is recorded but has no part in the motion.
    error = acceleration - net / system.masses
    np.testing.assert_allclose(error.std(axis=0, ddof=1), 0.1, rtol=0.1)


@pytest.mark.parametrize("domain", DOMAINS)
def test_forces_on_the_bodies_follow_the_textbook_matrices(domain):
    generator = np.random.default_rng(4)
    for count in (1, 2, 3, 3):
        system = random_lumped(count, generator, domain=domain)
        stiffness, damping = textbook_matrices(system)
        weights, layers = system.weights, system.layers
        state = slice(0, 2 * count)
        forces, nets = layers == ELEMENT, layers == NET
        # Paths state -> element force -> net force: F = -K q - C v, with
        # K and C symmetric because a coupling pushes both bodies apart.
        effect = weights[state][:, forces] @ weights[forces][:, nets]
        np.testing.assert_allclose(effect[:count], -stiffness, atol=1e-12)
        np.testing.assert_allclose(effect[count:], -damping, atol=1e-12)
        drive = np.zeros(count)
        drive[system.layout.driven] = 1.0
        np.testing.assert_array_equal(weights[2 * count][nets], drive)
        np.testing.assert_allclose(
            weights[nets][:, layers == ACCELERATION],
            np.diag(1.0 / system.masses),
        )


def test_true_coefficients_are_invariant_and_reversed_ones_are_not():
    system = two_bodies()
    dataset = lumped_dataset(
        system,
        np.random.default_rng(5),
        observational=1000,
        interventional=500,
        standardise=False,
    )
    truth, weights = dataset.true_adjacency, dataset.true_weights
    children = np.flatnonzero(system.layers > STATE)
    for regime in dataset.regimes:
        for node in children:
            parents = np.flatnonzero(truth[:, node])
            fitted, errors, _ = fit(regime.samples, node, parents)
            np.testing.assert_array_less(
                np.abs(fitted - weights[parents, node]), 5 * errors
            )
    # Regressed the other way round, a parent on its child: noise added to
    # the child widens the regressor and shrinks the slope.
    reference = dataset.regimes[0].samples
    moved = 0
    for regime in dataset.interventional:
        (child,) = regime.targets
        for parent in np.flatnonzero(truth[:, child]):
            pair = reference[:, [parent, child]].T
            if abs(np.corrcoef(pair)[0, 1]) < 0.5:
                continue
            before, error_before, _ = fit(reference, parent, [child])
            after, error_after, _ = fit(regime.samples, parent, [child])
            gap = abs(after[0] - before[0])
            assert gap > 5 * np.hypot(error_before[0], error_after[0])
            moved += 1
    assert moved >= 6


def test_an_intervention_widens_the_descendants_of_its_target():
    system = two_bodies()
    index = node_index(system)
    targets = [index[name] for name in ("s1", "s12", "s2", "a1")]
    dataset = lumped_dataset(
        system,
        np.random.default_rng(6),
        observational=2000,
        interventional=2000,
        targets=targets,
        alpha=2.0,
        standardise=False,
    )
    base = dataset.regimes[0].samples.std(axis=0, ddof=1)
    ratios = {
        regime.targets[0]: regime.samples.std(axis=0, ddof=1) / base
        for regime in dataset.interventional
    }
    for target, ratio in ratios.items():
        # The target keeps its own noise and gains alpha^2 times its
        # variance: sd grows by sqrt(1 + 4).
        assert ratio[target] == pytest.approx(np.sqrt(5.0), rel=0.06)
    for target in targets[:3]:
        reached = list(descendants(dataset.true_adjacency, target))
        assert reached and np.all(ratios[target][reached] > 1.15)
    # An accelerometer error is no force: nothing else moves beyond the
    # sampling error of a deviation from 2000 rows (about 2 per cent).
    sensor = index["a1"]
    others = np.arange(system.node_count) != sensor
    np.testing.assert_allclose(ratios[sensor][others], 1.0, atol=0.1)


@pytest.mark.parametrize("domain", DOMAINS)
def test_truth_lies_inside_both_admissible_masks_and_is_acyclic(domain):
    generator = np.random.default_rng(7)
    for count in (1, 2, 3, 3):
        system = random_lumped(count, generator, domain=domain)
        layers = np.array(
            [LAYER_OF[name.rstrip("0123456789")] for name in system.names]
        )
        np.testing.assert_array_equal(system.layers, layers)
        size = system.node_count
        into_children = np.broadcast_to(layers > STATE, (size, size))
        np.testing.assert_array_equal(
            system.admissible(ALL), into_children & ~np.eye(size, dtype=bool)
        )
        # Shortcuts over a layer (state -> net force) stay candidates;
        # edges within a layer or backwards do not.
        np.testing.assert_array_equal(
            system.admissible(LAYERED), layers[:, None] < layers[None, :]
        )
        truth = system.adjacency
        assert is_acyclic(truth)
        for mode in (ALL, LAYERED):
            assert not np.any(truth & ~system.admissible(mode))
    dataset = lumped_dataset(system, generator, targets=(), admissible=LAYERED)
    np.testing.assert_array_equal(
        dataset.admissible, system.admissible(LAYERED)
    )


def test_standardised_truth_describes_the_standardised_data():
    generator = np.random.default_rng(8)
    system = random_lumped(2, generator, domain=ELECTRICAL)
    dataset = lumped_dataset(
        system, generator, observational=2000, targets=(), known_noise=True
    )
    rows = dataset.regimes[0].samples
    np.testing.assert_allclose(rows.mean(axis=0), 0.0, atol=1e-12)
    np.testing.assert_allclose(rows.std(axis=0, ddof=1), 1.0)
    roots = system.layers == STATE
    np.testing.assert_allclose(dataset.noise_std[roots], 1.0)
    for node in np.flatnonzero(~roots):
        parents = np.flatnonzero(dataset.true_adjacency[:, node])
        fitted, errors, residual = fit(rows, node, parents)
        np.testing.assert_array_less(
            np.abs(fitted - dataset.true_weights[parents, node]), 5 * errors
        )
        spread = residual.std(ddof=len(parents) + 1)
        assert spread == pytest.approx(dataset.noise_std[node], rel=0.08)


def test_every_regime_is_standardised_in_the_units_of_regime_0():
    # The stability term compares coefficients between regimes, which are
    # comparable only in one set of units: those of the observational rows.
    system = two_bodies()
    index = node_index(system)
    targets = [index["s1"], index["F2"]]
    raw, standardised = (
        lumped_dataset(
            system,
            np.random.default_rng(12),
            observational=400,
            interventional=200,
            targets=targets,
            standardise=flag,
        )
        for flag in (False, True)
    )
    centre = raw.regimes[0].samples.mean(axis=0)
    scale = raw.regimes[0].samples.std(axis=0, ddof=1)
    for before, after in zip(raw.regimes, standardised.regimes, strict=True):
        assert after.targets == before.targets
        np.testing.assert_allclose(
            after.samples, (before.samples - centre) / scale, atol=1e-12
        )
    # In these units a regime shows the extra noise at its target.
    for regime in standardised.regimes[1:]:
        (node,) = regime.targets
        assert regime.samples[:, node].std(ddof=1) > 1.2


def test_noise_is_a_share_of_the_noise_free_spread_under_the_same_drive():
    system = two_bodies()
    index = node_index(system)
    targets = [index[name] for name in ("s1", "F2", "a1")]
    # A noise as large as the signal sets the observational spread of a
    # node well apart (by 40 % and more) from its noise-free spread.
    dataset = lumped_dataset(
        system,
        np.random.default_rng(9),
        observational=1500,
        interventional=1000,
        targets=targets,
        alpha=1.5,
        noise_share=1.0,
        standardise=False,
        known_noise=True,
    )
    # The drive of the observational run is the first draw of the
    # generator; the recorded drive column confirms the reconstruction.
    drive = lumped_drive(system, 1500, np.random.default_rng(9))
    clean = simulate_lumped(
        system,
        1500,
        np.zeros(system.node_count),
        np.random.default_rng(0),
        drive,
    )
    np.testing.assert_array_equal(
        dataset.regimes[0].samples[:, index["f"]], clean[:, index["f"]]
    )
    children = system.layers > STATE
    np.testing.assert_allclose(
        dataset.noise_std[children],
        clean.std(axis=0, ddof=1)[children],
        rtol=1e-12,
    )
    observed = dataset.regimes[0].samples.std(axis=0, ddof=1)
    np.testing.assert_array_equal(
        dataset.noise_std[~children], observed[~children]
    )
    # In the regime on k, k carries its own noise and the added one of
    # deviation alpha * sd(x_k), sd of the observational rows.
    for regime in dataset.interventional:
        (target,) = regime.targets
        parents = np.flatnonzero(dataset.true_adjacency[:, target])
        _, _, residual = fit(regime.samples, target, parents)
        expected = np.hypot(dataset.noise_std[target], 1.5 * observed[target])
        assert residual.std() == pytest.approx(expected, rel=0.08)


def test_rows_are_recorded_after_the_motion_has_settled():
    system = two_bodies()
    generator = np.random.default_rng(18)
    clean = np.zeros(system.node_count)
    # The first row of many short runs and the rows of one long run sample
    # the same stationary motion; 300 runs give the spread within 5 %.
    first = np.array(
        [simulate_lumped(system, 2, clean, generator)[0] for _ in range(300)]
    )
    rows = simulate_lumped(system, 3000, clean, generator)
    ratio = first.std(axis=0) / rows.std(axis=0)
    np.testing.assert_allclose(ratio, 1.0, rtol=0.2)


def test_the_drive_is_a_stationary_ornstein_uhlenbeck_process():
    system = two_bodies(spacing=1, drive_time=0.5, drive_std=2.0)
    generator = np.random.default_rng(19)
    drive = lumped_drive(system, 200_000, generator)
    # About 4000 correlation times: the deviation is known within 1.1 %.
    assert drive.std() == pytest.approx(2.0, rel=0.05)
    decay = np.exp(-system.time_step / system.drive_time)
    lagged = np.corrcoef(drive[:-1], drive[1:])[0, 1]
    assert lagged == pytest.approx(decay, abs=0.003)
    starts = [lumped_drive(system, 2, generator)[0] for _ in range(2000)]
    assert np.std(starts) == pytest.approx(2.0, rel=0.08)


@pytest.mark.parametrize(
    ("count", "domain"), [(2, MECHANICAL), (3, ELECTRICAL)]
)
def test_random_layouts_are_valid_and_give_distinct_true_graphs(count, domain):
    generator = np.random.default_rng(11)
    ranges = RANGES[domain]
    graphs = set()
    for _ in range(30):
        system = random_lumped(count, generator, domain=domain)
        graphs.add((system.names, system.adjacency.tobytes()))
        stiffness, _ = textbook_matrices(system)
        assert np.linalg.eigvalsh(stiffness).min() > 0
        coupled = {
            element.bodies[0]
            for element in system.layout.elements
            if element.is_coupling
        }
        assert coupled == set(range(count - 1))
        assert system.decay_rate >= MIN_DECAY_RATE
        assert system.spacing * system.time_step >= 1 / system.decay_rate
        springs = np.array(
            [element.kind == SPRING for element in system.layout.elements]
        )
        if domain == MECHANICAL:
            low, high = ranges["stiffness"]
            stiff = system.coefficients[springs]
            mass_range = ranges["mass"]
        else:
            low, high = ranges["capacitance"]
            stiff = 1.0 / system.coefficients[springs]
            mass_range = ranges["inductance"]
        assert np.all((stiff >= low) & (stiff <= high))
        assert np.all(
            (system.masses >= mass_range[0]) & (system.masses <= mass_range[1])
        )
    assert len(graphs) >= 10
    single = random_lumped(1, generator)
    assert single.layout.elements == (
        Element(SPRING, (0,)),
        Element(DAMPER, (0,)),
    )


def test_datasets_are_reproducible_under_a_seed():
    first = random_lumped(2, np.random.default_rng(12))
    second = random_lumped(2, np.random.default_rng(12))
    assert first.layout == second.layout
    assert first.spacing == second.spacing
    np.testing.assert_array_equal(first.masses, second.masses)
    np.testing.assert_array_equal(first.coefficients, second.coefficients)
    one, two, other = (
        lumped_dataset(system, np.random.default_rng(seed))
        for system, seed in ((first, 13), (second, 13), (first, 14))
    )
    for left, right in zip(one.regimes, two.regimes):
        np.testing.assert_array_equal(left.samples, right.samples)
    np.testing.assert_array_equal(one.true_weights, two.true_weights)
    assert not np.allclose(one.regimes[0].samples, other.regimes[0].samples)


def test_the_electrical_reading_renames_the_same_system():
    mechanical = two_bodies()
    electrical = replace(mechanical, domain=ELECTRICAL)
    assert electrical.names == (
        "q1", "q2", "i1", "i2", "e",
        "uC1", "uC12", "uC2", "uR1", "uR12", "uR2",
        "uL1", "uL2", "di1", "di2",
    )  # fmt: skip
    np.testing.assert_array_equal(electrical.weights, mechanical.weights)
    index = node_index(mechanical)
    targets = (index["s1"], index["F2"])
    first, second = (
        lumped_dataset(system, np.random.default_rng(15), targets=targets)
        for system in (mechanical, electrical)
    )
    for left, right in zip(first.regimes, second.regimes):
        np.testing.assert_array_equal(left.samples, right.samples)


def test_layout_descriptions_name_the_elements_of_each_reading():
    system = two_bodies()
    assert describe_layout(system) == (
        "2 bodies, drive on body 1; wall: k1 k2 c1 c2; coupling: k12 c12"
    )
    assert describe_layout(replace(system, domain=ELECTRICAL)) == (
        "2 loops, e.m.f. in loop 1; own: C1 C2 R1 R2; shared: C12 R12"
    )
    single = random_lumped(1, np.random.default_rng(16))
    assert describe_layout(single) == "1 body, drive on body 1; wall: k1 c1"


def single_body(elements, **settings):
    return LumpedSystem(
        Layout(1, elements, 0), [1.0], [1.0] * len(elements), **settings
    )


@pytest.mark.parametrize(
    ("system", "reason"),
    [
        (
            single_body(
                (Element(SPRING, (0,)), Element(DAMPER, (0,))), time_step=2.0
            ),
            "time step is too long",
        ),
        (single_body((Element(SPRING, (0,)),)), "undamped"),
        (single_body((Element(DAMPER, (0,)),)), "body 1 is not held"),
        # Equal bodies on equal springs swing together without moving
        # the damper between them.
        (
            LumpedSystem(
                Layout(
                    2,
                    (
                        Element(SPRING, (0,)),
                        Element(SPRING, (0, 1)),
                        Element(SPRING, (1,)),
                        Element(DAMPER, (0, 1)),
                    ),
                    0,
                ),
                [1.0, 1.0],
                [1.0, 0.5, 1.0, 0.3],
            ),
            "undamped",
        ),
    ],
)
def test_a_motion_that_diverges_or_never_settles_raises(system, reason):
    with pytest.raises(ValueError, match=f"diverges.*{reason}"):
        lumped_dataset(system, np.random.default_rng(0))


def test_a_body_out_of_reach_of_the_drive_raises():
    layout = Layout(
        2,
        (
            Element(SPRING, (0,)),
            Element(SPRING, (1,)),
            Element(DAMPER, (0,)),
            Element(DAMPER, (1,)),
        ),
        0,
    )
    system = LumpedSystem(layout, [1.0, 1.0], [1.0, 1.0, 0.5, 0.5])
    with pytest.raises(ValueError, match="q2 is identically zero"):
        lumped_dataset(system, np.random.default_rng(0))


def test_inconsistent_input_is_refused():
    spring = Element(SPRING, (0,))
    with pytest.raises(ValueError, match="Unknown element"):
        Element("rod", (0,))
    with pytest.raises(ValueError, match="neighbours"):
        Element(SPRING, (0, 2))
    with pytest.raises(ValueError, match="outside"):
        Layout(2, (Element(SPRING, (1, 2)),), 0)
    with pytest.raises(ValueError, match="twice"):
        Layout(2, (spring, spring), 0)
    with pytest.raises(ValueError, match="driven"):
        Layout(2, (spring,), 2)
    with pytest.raises(ValueError, match="1 to 9"):
        Layout(10, (spring,), 0)
    layout = Layout(1, (spring, Element(DAMPER, (0,))), 0)
    with pytest.raises(ValueError, match="Expected 1 masses"):
        LumpedSystem(layout, [1.0, 2.0], [1.0, 1.0])
    with pytest.raises(ValueError, match="positive"):
        LumpedSystem(layout, [1.0], [1.0, -1.0])
    with pytest.raises(ValueError, match="not one of"):
        LumpedSystem(layout, [1.0], [1.0, 1.0], domain="thermal")
    with pytest.raises(ValueError, match="spacing"):
        LumpedSystem(layout, [1.0], [1.0, 1.0], spacing=0)
    system = LumpedSystem(layout, [1.0], [1.0, 1.0])
    with pytest.raises(ValueError, match="not one of"):
        system.admissible("chain")
    generator = np.random.default_rng(0)
    with pytest.raises(ValueError, match="state and drive"):
        lumped_dataset(system, generator, targets=(0,))
    with pytest.raises(ValueError, match="noise share"):
        lumped_dataset(system, generator, noise_share=0.0)
    noise = np.full(system.node_count, 0.1)
    with pytest.raises(ValueError, match="recorded without noise"):
        simulate_lumped(system, 10, noise, generator)
    drive = lumped_drive(system, 10, generator)
    with pytest.raises(ValueError, match="one value per step"):
        simulate_lumped(
            system, 11, np.zeros(system.node_count), generator, drive
        )
    with pytest.raises(ValueError, match="Give the ranges"):
        random_lumped(2, generator, ranges=RANGES[ELECTRICAL])


def test_the_scorer_takes_a_lumped_dataset():
    generator = np.random.default_rng(17)
    dataset = lumped_dataset(
        random_lumped(2, generator), generator, admissible=LAYERED
    )
    scorer = DagScorer(
        dataset,
        ScoreOptions(stability_weight=1.0, resamples=20),
        np.random.default_rng(0),
    )
    truth = scorer.loss(dataset.true_mask)
    assert truth < scorer.loss(dataset.space.empty())
