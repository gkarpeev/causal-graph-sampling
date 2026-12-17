"""Lumped-element networks with a sensor on every element.

N bodies on a line. A body may have a spring and a damper to the wall,
neighbours may be coupled by a spring and a damper, and one body is pushed
by a measured drive f. Sensors record, at the same instants, the state
(positions q_i, velocities v_i), the drive, the force of every element, the
net force F_i of every body and its acceleration a_i. At one instant the
readings form a linear SCM with mediators:

    wall spring      s_i  = -k_i q_i                        + eta
    coupling spring  s_ij = k_ij (q_j - q_i)                + eta
    wall damper      d_i  = -c_i v_i                        + eta
    coupling damper  d_ij = c_ij (v_j - v_i)                + eta
    net force        F_i  = sum of element forces on i [+ f] + eta
    acceleration     a_i  = F_i / m_i                        + eta

A coupling element between i and j = i + 1 pushes body i with its force
and body j with minus its force. State and drive are roots: nothing at the
same instant explains them, so no edge into them is admissible. The layers
state and drive -> element forces -> net forces -> accelerations order the
true graph, which changes with the set of elements present.

Time is discrete: semi-implicit Euler, v' = v + dt F / m, q' = q + dt v',
from rest, with an Ornstein-Uhlenbeck drive; rows are recorded every
``spacing`` steps after a burn-in. Every eta is drawn afresh at every step.
The eta of an element force or of a net force is a force: it enters the net
force, accelerates the body and so reaches every later state. The eta of an
accelerometer is the error of the sensor: it is recorded and goes nowhere.
Hence every recorded non-root variable is its linear function of the
recorded parents plus a noise drawn after the current state was fixed,
which is the SCM above. State and drive are recorded exactly: a noisy
position sensor would make an element force depend on a position that no
sensor shows.

The noise of a non-root node has the deviation nu * sd of the node's
noise-free signal, so that nu means the same for every node. A ``"noise"``
regime on node k reruns the system with an extra independent noise at k
that acts like the own noise of k. Through the dynamics it also changes the
spread of the state, which in the graph of one instant is not a descendant
of k; the mechanism of every node stays the same.

The electrical reading uses the same equations and only other names: loop
charge q, current i, e.m.f. e, capacitor voltage uC, resistor voltage uR,
loop voltage uL (across the inductance) and current derivative di, with
m = L, k = 1/C and c = R. Element voltages of a shared element are taken
in the direction of the loop with the lower number.
"""

from dataclasses import dataclass, replace
from functools import cached_property

import numpy as np
from scipy.signal import lfilter

from .data import NOISE, Dataset, Regime

MECHANICAL = "mechanical"
ELECTRICAL = "electrical"
DOMAINS = (MECHANICAL, ELECTRICAL)
SPRING = "spring"
DAMPER = "damper"
ALL = "all"
LAYERED = "layered"
ADMISSIBLE_MODES = (ALL, LAYERED)

# Layers of the variables, in the order of causation at one instant.
STATE, ELEMENT, NET, ACCELERATION = range(4)

# Default ranges of the random parameters. The electrical reading draws L,
# C and R. With these numbers the natural frequencies of both readings lie
# between about 0.3 and 3 rad per time unit, and the default time step
# makes about a hundred steps or more in the shortest period. Read the
# electrical numbers in H, F and ohm with time in seconds, or in mH, mF and
# ohm with time in milliseconds.
RANGES = {
    MECHANICAL: {
        "mass": (0.5, 2.0),
        "stiffness": (0.5, 2.0),
        "damping": (0.2, 1.0),
    },
    ELECTRICAL: {
        "inductance": (0.5, 2.0),
        "capacitance": (0.5, 2.0),
        "resistance": (0.2, 1.0),
    },
}

# The burn-in lasts until the state of rest at the start has faded to this
# share of its effect: rho^steps <= SETTLING, rho the spectral radius of one
# step. The variance then lacks about SETTLING^2 of its stationary value
# (a few times more when two modes nearly coincide).
SETTLING = 1e-3
# A system that needs a longer burn-in counts as one that never settles.
MAX_BURN_IN = 1_000_000
# An undamped mode has rho = 1 up to rounding; only a larger rho means that
# the time step is too long.
RADIUS_TOLERANCE = 1e-9
# random_lumped keeps systems whose slowest mode fades at least this fast,
# per time unit; the burn-in then lasts at most about 350 time units.
MIN_DECAY_RATE = 0.02
MAX_ATTEMPTS = 1000


@dataclass(frozen=True)
class _Reading:
    """Names of one physical reading of the equations."""

    position: str
    velocity: str
    drive: str
    spring_force: str
    damper_force: str
    net: str
    acceleration: str
    spring: str
    damper: str
    body: str
    bodies: str
    wall: str
    coupling: str
    driven: str


_READINGS = {
    MECHANICAL: _Reading(
        position="q", velocity="v", drive="f",
        spring_force="s", damper_force="d", net="F", acceleration="a",
        spring="k", damper="c", body="body", bodies="bodies",
        wall="wall", coupling="coupling", driven="drive on body",
    ),
    ELECTRICAL: _Reading(
        position="q", velocity="i", drive="e",
        spring_force="uC", damper_force="uR", net="uL", acceleration="di",
        spring="C", damper="R", body="loop", bodies="loops",
        wall="own", coupling="shared", driven="e.m.f. in loop",
    ),
}  # fmt: skip


@dataclass(frozen=True)
class Element:
    """A spring or a damper of body i, bodies numbered from 0: ``bodies``
    is (i,) for an element to the wall, (i, i + 1) for one between
    neighbours."""

    kind: str
    bodies: tuple

    def __post_init__(self):
        bodies = tuple(int(body) for body in self.bodies)
        object.__setattr__(self, "bodies", bodies)
        if self.kind not in (SPRING, DAMPER):
            raise ValueError(f"Unknown element {self.kind!r}")
        if len(bodies) not in (1, 2) or bodies[0] < 0:
            raise ValueError("An element ties one body, or two neighbours")
        if len(bodies) == 2 and bodies[1] != bodies[0] + 1:
            raise ValueError("Only neighbours on the line can be coupled")

    @property
    def is_coupling(self):
        return len(self.bodies) == 2


@dataclass(frozen=True)
class Layout:
    """Which elements exist and which body the drive pushes.

    The element forces are variables in the order of ``elements``.
    """

    body_count: int
    elements: tuple
    driven: int

    def __post_init__(self):
        object.__setattr__(self, "elements", tuple(self.elements))
        # Names join two body numbers without a separator (s12), which is
        # unambiguous only for one-digit numbers.
        if not 1 <= self.body_count <= 9:
            raise ValueError("A layout has from 1 to 9 bodies")
        for element in self.elements:
            if not isinstance(element, Element):
                raise TypeError("Elements must be Element objects")
            if element.bodies[-1] >= self.body_count:
                raise ValueError(f"{element} is outside the chain")
        if len(set(self.elements)) != len(self.elements):
            raise ValueError("An element appears twice")
        if not 0 <= self.driven < self.body_count:
            raise ValueError("The driven body is not in the chain")


@dataclass(frozen=True, eq=False)
class LumpedSystem:
    """A layout with its parameters and the settings of its simulation.

    ``masses`` has one entry per body; ``coefficients`` gives k of a spring
    or c of a damper, in the order of the layout's elements. ``time_step``
    is dt, ``spacing`` the number of steps between recorded rows,
    ``drive_time`` and ``drive_std`` the correlation time and the standard
    deviation of the drive. ``domain`` changes only the names.
    """

    layout: Layout
    masses: np.ndarray
    coefficients: np.ndarray
    domain: str = MECHANICAL
    time_step: float = 0.02
    spacing: int = 50
    drive_time: float = 1.0
    drive_std: float = 1.0

    def __post_init__(self):
        if not isinstance(self.layout, Layout):
            raise TypeError("The layout must be a Layout")
        for name, size in (
            ("masses", self.layout.body_count),
            ("coefficients", len(self.layout.elements)),
        ):
            values = np.array(getattr(self, name), dtype=float)
            values.setflags(write=False)
            object.__setattr__(self, name, values)
            if values.shape != (size,):
                raise ValueError(f"Expected {size} {name}")
            if not np.all(np.isfinite(values) & (values > 0)):
                raise ValueError(f"The {name} must be positive and finite")
        if self.domain not in DOMAINS:
            raise ValueError(f"{self.domain!r} is not one of {DOMAINS}")
        for name in ("time_step", "drive_time", "drive_std"):
            value = getattr(self, name)
            if not (np.isfinite(value) and value > 0):
                raise ValueError(f"The {name} must be positive and finite")
        if int(self.spacing) != self.spacing or self.spacing < 1:
            raise ValueError("The spacing is a whole number of steps >= 1")
        object.__setattr__(self, "spacing", int(self.spacing))

    @property
    def body_count(self):
        return self.layout.body_count

    @property
    def node_count(self):
        return 4 * self.body_count + 1 + len(self.layout.elements)

    @cached_property
    def _blocks(self):
        """Positions, velocities, drive, element forces, net forces and
        accelerations: where each block sits in a row."""
        count = self.body_count
        forces = 2 * count + 1
        nets = forces + len(self.layout.elements)
        return (
            slice(0, count),
            slice(count, 2 * count),
            2 * count,
            slice(forces, nets),
            slice(nets, nets + count),
            slice(nets + count, nets + 2 * count),
        )

    @cached_property
    def names(self):
        reading = _READINGS[self.domain]
        numbers = [str(body + 1) for body in range(self.body_count)]
        forces = [
            (
                reading.spring_force
                if element.kind == SPRING
                else reading.damper_force
            )
            + "".join(str(body + 1) for body in element.bodies)
            for element in self.layout.elements
        ]
        return (
            tuple(reading.position + number for number in numbers)
            + tuple(reading.velocity + number for number in numbers)
            + (reading.drive,)
            + tuple(forces)
            + tuple(reading.net + number for number in numbers)
            + tuple(reading.acceleration + number for number in numbers)
        )

    @cached_property
    def layers(self):
        """Layer of every node: STATE (state and drive), ELEMENT, NET or
        ACCELERATION."""
        count = self.body_count
        layers = np.repeat(
            [STATE, ELEMENT, NET, ACCELERATION],
            [2 * count + 1, len(self.layout.elements), count, count],
        )
        layers.setflags(write=False)
        return layers

    @cached_property
    def _element_matrix(self):
        """E x 2N: element forces from the state (q, v), without noise."""
        count = self.body_count
        matrix = np.zeros((len(self.layout.elements), 2 * count))
        for row, (element, value) in enumerate(
            zip(self.layout.elements, self.coefficients)
        ):
            # A spring reads positions, a damper velocities.
            offset = 0 if element.kind == SPRING else count
            first = element.bodies[0]
            matrix[row, offset + first] = -value
            if element.is_coupling:
                matrix[row, offset + first + 1] = value
        return matrix

    @cached_property
    def _incidence(self):
        """N x E: the sign with which each element force enters each net
        force. A coupling element pushes its bodies in opposite directions
        (Newton's third law)."""
        matrix = np.zeros((self.body_count, len(self.layout.elements)))
        for column, element in enumerate(self.layout.elements):
            matrix[element.bodies[0], column] = 1.0
            if element.is_coupling:
                matrix[element.bodies[1], column] = -1.0
        return matrix

    @cached_property
    def _drive_column(self):
        column = np.zeros(self.body_count)
        column[self.layout.driven] = 1.0
        return column

    @cached_property
    def weights(self):
        """True weights of the SCM at one instant, W[j, i] for j -> i."""
        _, _, drive, forces, nets, accelerations = self._blocks
        state = slice(0, 2 * self.body_count)
        weights = np.zeros((self.node_count, self.node_count))
        weights[state, forces] = self._element_matrix.T
        weights[forces, nets] = self._incidence.T
        weights[drive, nets] = self._drive_column
        weights[nets, accelerations] = np.diag(1.0 / self.masses)
        weights.setflags(write=False)
        return weights

    @property
    def adjacency(self):
        return self.weights != 0

    def admissible(self, mode=ALL):
        """Candidate edges: ``"all"`` allows every edge into a non-root
        node; ``"layered"`` only edges from an earlier layer to a later
        one, shortcuts such as state -> net force included."""
        layers = self.layers
        count = self.node_count
        if mode == ALL:
            into_non_roots = np.broadcast_to(layers > STATE, (count, count))
            return into_non_roots & ~np.eye(count, dtype=bool)
        if mode == LAYERED:
            return layers[:, None] < layers[None, :]
        raise ValueError(f"{mode!r} is not one of {ADMISSIBLE_MODES}")

    @cached_property
    def _kick(self):
        """2N x N: change of (q, v) in one step per unit of acceleration."""
        count, step = self.body_count, self.time_step
        return np.vstack([step**2 * np.eye(count), step * np.eye(count)])

    @cached_property
    def step_matrix(self):
        """Phi of one step of the state x = (q, v) without noise and drive:
        v' = v + dt F / m and q' = q + dt v' with F = -K q - C v give
        x' = Phi x."""
        count, step = self.body_count, self.time_step
        response = (
            self._incidence @ self._element_matrix / self.masses[:, None]
        )
        identity, zero = np.eye(count), np.zeros((count, count))
        drift = np.block([[identity, step * identity], [zero, identity]])
        matrix = drift + self._kick @ response
        matrix.setflags(write=False)
        return matrix

    @property
    def decay_rate(self):
        """-ln(rho) / dt: per time unit, the rate at which the slowest mode
        fades; zero or negative when the motion does not settle."""
        radius = _spectral_radius(self.step_matrix)
        return float(-np.log(radius) / self.time_step)


def _spectral_radius(matrix):
    return float(np.max(np.abs(np.linalg.eigvals(matrix))))


def _unheld_body(layout):
    """A body that no chain of springs ties to the wall, or None."""
    springs = [
        element for element in layout.elements if element.kind == SPRING
    ]
    held = {
        element.bodies[0] for element in springs if not element.is_coupling
    }
    changed = True
    while changed:
        changed = False
        for element in springs:
            if element.is_coupling and len(held & set(element.bodies)) == 1:
                held |= set(element.bodies)
                changed = True
    missing = sorted(set(range(layout.body_count)) - held)
    return missing[0] if missing else None


def _uncoupled_pair(layout):
    """The first body of a pair of neighbours with no element between
    them, or None."""
    coupled = {
        element.bodies[0] for element in layout.elements if element.is_coupling
    }
    missing = sorted(set(range(layout.body_count - 1)) - coupled)
    return missing[0] if missing else None


def _burn_in(system):
    """Steps until the state of rest at the start has faded; raises if the
    motion diverges or never settles."""
    radius = _spectral_radius(system.step_matrix)
    steps = np.inf
    if radius < 1:
        steps = np.ceil(np.log(SETTLING) / np.log(radius))
    if steps <= MAX_BURN_IN:
        return int(steps)
    reading = _READINGS[system.domain]
    body = _unheld_body(system.layout)
    if body is not None:
        reason = f"{reading.body} {body + 1} is not held by any spring"
    elif radius > 1 + RADIUS_TOLERANCE:
        reason = "the time step is too long for the fastest mode"
    else:
        reason = "a mode is undamped or damped too weakly"
    raise ValueError(
        f"The simulation diverges or never settles: {reason} (spectral "
        f"radius of one step {radius:.12f})"
    )


def _recorded_steps(system, rows):
    """Steps at which rows are recorded: after the burn-in, every
    ``spacing`` steps."""
    if rows < 2:
        raise ValueError("A run records at least two rows")
    return _burn_in(system) + system.spacing * np.arange(rows)


def lumped_drive(system, rows, rng):
    """The drive at every step of a run that records ``rows`` rows.

    An Ornstein-Uhlenbeck process, stationary from the first step, in its
    exact discretisation f' = r f + s sqrt(1 - r^2) e with
    r = exp(-dt / drive_time) and s = ``drive_std``.
    """
    steps = _recorded_steps(system, rows)[-1] + 1
    decay = np.exp(-system.time_step / system.drive_time)
    shocks = system.drive_std * rng.standard_normal(steps)
    shocks[1:] *= np.sqrt(1.0 - decay**2)
    return lfilter([1.0], [1.0, -decay], shocks)


def _checked_noise(system, noise_std):
    noise_std = np.asarray(noise_std, dtype=float)
    if noise_std.shape != (system.node_count,):
        raise ValueError("One noise deviation per node")
    if not np.all(np.isfinite(noise_std) & (noise_std >= 0)):
        raise ValueError("Noise deviations must be finite and >= 0")
    if np.any(noise_std[system.layers == STATE] != 0):
        raise ValueError("State and drive are recorded without noise")
    return noise_std


def _integrate(system, accelerations):
    """States (q, v) at every step, from rest, given the part of the
    acceleration that the state does not explain."""
    pushes = accelerations @ system._kick.T
    step = system.step_matrix
    states = np.empty_like(pushes)
    state = np.zeros(2 * system.body_count)
    for index, push in enumerate(pushes):
        states[index] = state
        state = step @ state + push
    return states


def simulate_lumped(system, rows, noise_std, rng, drive=None):
    """Recorded rows (``rows`` x n) of every variable, in the order of
    ``system.names``.

    ``noise_std`` is the deviation of eta of every node: zero for state and
    drive, which are recorded exactly, and >= 0 for the others; all zeros
    give the noise-free run. ``drive`` is the drive at every step, from
    ``lumped_drive`` with the same ``rows``; None draws a new one.
    """
    noise_std = _checked_noise(system, noise_std)
    recorded = _recorded_steps(system, rows)
    steps = recorded[-1] + 1
    if drive is None:
        drive = lumped_drive(system, rows, rng)
    drive = np.asarray(drive, dtype=float)
    if drive.shape != (steps,):
        raise ValueError(f"The drive must give one value per step: {steps}")
    _, _, _, forces, nets, accelerations = system._blocks
    count, incidence = system.body_count, system._incidence
    force_noise = noise_std[forces] * rng.standard_normal(
        (steps, len(system.layout.elements))
    )
    net_noise = noise_std[nets] * rng.standard_normal((steps, count))
    sensor_noise = noise_std[accelerations] * rng.standard_normal(
        (rows, count)
    )
    # The part of every net force that the current state does not explain.
    outside = (
        force_noise @ incidence.T
        + np.outer(drive, system._drive_column)
        + net_noise
    )
    state = _integrate(system, outside / system.masses)[recorded]
    force = state @ system._element_matrix.T + force_noise[recorded]
    net = (
        force @ incidence.T
        + np.outer(drive[recorded], system._drive_column)
        + net_noise[recorded]
    )
    acceleration = net / system.masses + sensor_noise
    return np.column_stack([state, drive[recorded], force, net, acceleration])


def _checked_targets(system, targets):
    non_roots = np.flatnonzero(system.layers > STATE)
    if targets is None:
        return tuple(non_roots.tolist())
    targets = tuple(int(node) for node in targets)
    if any(node not in non_roots for node in targets):
        raise ValueError("Only nodes outside the state and drive are targets")
    if len(set(targets)) != len(targets):
        raise ValueError("Targets must be distinct")
    return targets


def lumped_dataset(
    system,
    rng,
    observational=300,
    interventional=100,
    targets=None,
    alpha=1.0,
    noise_share=0.1,
    standardise=True,
    admissible=ALL,
    known_noise=False,
):
    """Observational regime and one ``"noise"`` regime per target node.

    The noise deviation of a non-root node is ``noise_share`` times the
    standard deviation of its signal in a noise-free run with the drive of
    the observational run. The regime on node k reruns the system with a
    new drive and an extra noise at k of deviation alpha * sd(x_k), sd from
    the observational rows; the extra noise acts like the own noise of k.
    ``targets`` are all non-root nodes by default.

    ``standardise`` centres and scales every regime by the mean and the
    standard deviation of regime 0, as ``scm.make_dataset`` does; the true
    weights become W[j, i] sd_j / sd_i and the noise deviations are divided
    by sd. ``admissible`` is a mode of ``LumpedSystem.admissible``. With
    ``known_noise`` the dataset carries the noise deviations; a root, which
    no candidate parent explains, gets its observational deviation.
    """
    targets = _checked_targets(system, targets)
    if alpha < 0:
        raise ValueError("The intervention deviation must be non-negative")
    if not noise_share > 0:
        raise ValueError("The noise share must be positive")
    roots = system.layers == STATE
    drive = lumped_drive(system, observational, rng)
    clean = simulate_lumped(
        system, observational, np.zeros(system.node_count), rng, drive
    )
    clean_spread = clean.std(axis=0, ddof=1)
    for name, spread in zip(system.names, clean_spread):
        if spread == 0:
            raise ValueError(
                f"{name} is identically zero in the noise-free run: is "
                "every body coupled to the driven one?"
            )
    noise_std = np.where(roots, 0.0, noise_share * clean_spread)
    samples = simulate_lumped(system, observational, noise_std, rng, drive)
    regimes = [Regime(samples)]
    spread = samples.std(axis=0, ddof=1)
    for node in targets:
        intervened = noise_std.copy()
        # Two independent Gaussian terms at one node are one Gaussian term
        # with the summed variance.
        intervened[node] = np.hypot(noise_std[node], alpha * spread[node])
        samples = simulate_lumped(system, interventional, intervened, rng)
        regimes.append(Regime(samples, (node,), NOISE))
    weights = system.weights
    known = np.where(roots, spread, noise_std)
    if standardise:
        centre = regimes[0].samples.mean(axis=0)
        scale = regimes[0].samples.std(axis=0, ddof=1)
        regimes = [
            Regime(
                (regime.samples - centre) / scale, regime.targets, regime.kind
            )
            for regime in regimes
        ]
        weights = weights * scale[:, None] / scale[None, :]
        known = known / scale
    return Dataset(
        names=system.names,
        regimes=tuple(regimes),
        admissible=system.admissible(admissible),
        noise_std=known if known_noise else None,
        true_adjacency=system.adjacency,
        true_weights=weights,
    )


def _possible_elements(body_count):
    """Every element a chain can have, springs first, along the chain."""
    return tuple(
        Element(kind, bodies)
        for kind in (SPRING, DAMPER)
        for first in range(body_count)
        for bodies in ((first,), (first, first + 1))
        if bodies[-1] < body_count
    )


def _checked_ranges(domain, ranges):
    if domain not in DOMAINS:
        raise ValueError(f"{domain!r} is not one of {DOMAINS}")
    ranges = RANGES[domain] if ranges is None else ranges
    if set(ranges) != set(RANGES[domain]):
        raise ValueError(f"Give the ranges of {sorted(RANGES[domain])}")
    for low, high in ranges.values():
        if not 0 < low <= high:
            raise ValueError("A range of a parameter must be 0 < low <= high")
    return ranges


def _random_parameters(layout, domain, ranges, rng):
    """Masses and coefficients, uniform in the ranges of the domain."""
    count, size = layout.body_count, len(layout.elements)
    if domain == MECHANICAL:
        masses = rng.uniform(*ranges["mass"], size=count)
        stiffness = rng.uniform(*ranges["stiffness"], size=size)
        damping = rng.uniform(*ranges["damping"], size=size)
    else:
        masses = rng.uniform(*ranges["inductance"], size=count)
        stiffness = 1.0 / rng.uniform(*ranges["capacitance"], size=size)
        damping = rng.uniform(*ranges["resistance"], size=size)
    springs = np.array([element.kind == SPRING for element in layout.elements])
    return masses, np.where(springs, stiffness, damping)


def random_lumped(
    body_count,
    rng,
    domain=MECHANICAL,
    element_probability=0.5,
    ranges=None,
):
    """A random layout with random parameters.

    Every possible element (a spring and a damper to the wall for each
    body and between each pair of neighbours) exists independently with
    ``element_probability``; the driven body is uniform. Masses and
    coefficients are uniform in ``ranges``, by default ``RANGES[domain]``;
    the electrical reading draws L, C and R and uses m = L, k = 1/C, c = R.

    A draw is kept when every body is held by springs to the wall (else it
    drifts away), every pair of neighbours is coupled (else part of the
    chain never feels the drive) and the slowest mode fades at least at
    ``MIN_DECAY_RATE`` (else the motion grows or settles too slowly);
    otherwise layout and parameters are drawn again. Rows of the system are
    one relaxation time 1 / ``decay_rate`` apart, and at least one
    correlation time of the drive: closer rows of a lightly damped system
    repeat each other.
    """
    ranges = _checked_ranges(domain, ranges)
    if not 0 < element_probability <= 1:
        raise ValueError("The element probability must lie in (0, 1]")
    possible = _possible_elements(body_count)
    for _ in range(MAX_ATTEMPTS):
        present = rng.random(len(possible)) < element_probability
        layout = Layout(
            body_count,
            tuple(element for element, keep in zip(possible, present) if keep),
            int(rng.integers(body_count)),
        )
        if _unheld_body(layout) is not None:
            continue
        if _uncoupled_pair(layout) is not None:
            continue
        masses, coefficients = _random_parameters(layout, domain, ranges, rng)
        system = LumpedSystem(layout, masses, coefficients, domain)
        if system.decay_rate >= MIN_DECAY_RATE:
            interval = max(1.0 / system.decay_rate, system.drive_time)
            spacing = int(np.ceil(interval / system.time_step))
            return replace(system, spacing=spacing)
    raise ValueError(
        f"No admissible system in {MAX_ATTEMPTS} draws: widen the ranges or "
        "raise the element probability"
    )


def describe_layout(system):
    """Short text of the layout for reports, for example
    "2 bodies, drive on body 1; wall: k1 k2 c1; coupling: k12 c12"."""
    reading = _READINGS[system.domain]
    layout = system.layout
    symbols = {SPRING: reading.spring, DAMPER: reading.damper}

    def label(element):
        numbers = "".join(str(body + 1) for body in element.bodies)
        return symbols[element.kind] + numbers

    count = layout.body_count
    parts = [
        f"{count} {reading.bodies if count > 1 else reading.body}, "
        f"{reading.driven} {layout.driven + 1}"
    ]
    for word, coupling in ((reading.wall, False), (reading.coupling, True)):
        labels = [
            label(element)
            for element in layout.elements
            if element.is_coupling == coupling
        ]
        if labels:
            parts.append(f"{word}: {' '.join(labels)}")
    return "; ".join(parts)
