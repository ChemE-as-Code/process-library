"""The fed-batch fermenter of `penicillin_fermenter.py` as an FMI 2.0 co-simulation slave.

Built with `scripts/build_fmu.py` into `build/` and not committed: an FMU is a zip with a
compiled binary in it, which no reviewer can read and which belongs to the machine that built it
(D-059). The model is the source; the FMU is an export of it, like a rendered P&ID.

What it is for: letting the batch run inside something else. The states and the kinetics are the
same module's; what the FMU adds is a boundary -- the feed rate, the transfer coefficient and
the broth temperature's effect are inputs, so a batch controller, a utility model or a second
FMU (the chilled-water system, the air compressors) can drive them and read the oxygen and heat
demand back. Nine of these, staggered at 30.2 h (process/recipe.yaml), is the plant-wide
question the single-vessel script cannot answer: whether the chiller and the air plant see nine
batches' peaks at once (OI-33).

Interface
---------
inputs      feed_m3_h, kla_1_h              (both ignored while internal_feed / internal_kla)
parameters  internal_feed, internal_kla, mu_p, mu_x, m_s, y_xs, y_ps, kla_1_h, o_sat,
            x_0, s_0, p_0, v_0
outputs     biomass_kg_m3, substrate_kg_m3, penicillin_kg_m3, oxygen_mol_m3,
            dissolved_oxygen_percent, volume_m3, our_mol_m3_h, oxygen_kmol_h,
            metabolic_heat_kw, penicillin_kg, biomass_kg, oxygen_uptake_kg, substrate_fed_kg

The slave subdivides each communication step into integration steps of at most
`stable_step(kinetics)` (0.0053 h at kLa = 350 1/h), so the master may step in hours without
the oxygen state going unstable. Time is in hours, which is what the model is written in: an
importer that assumes seconds will read the batch as 230 s. FMI has no unit enforcement across
a co-simulation boundary; the variables carry their unit in the name for that reason.
"""

from __future__ import annotations

from pythonfmu import Fmi2Causality, Fmi2Slave, Fmi2Variability, Boolean, Real

from penicillin_fermenter import (  # the project file the FMU carries in resources/
    M_O2,
    Batch,
    Feed,
    Kinetics,
    derivatives,
    oxygen_uptake,
    stable_step,
)

#: Metabolic heat per mole of oxygen taken up, kJ/mol (D-009, SRC-11).
HEAT_PER_O2_KJ = 460.0


class PenicillinFermenter(Fmi2Slave):
    """One fed-batch penicillin fermenter (R-201A..J)."""

    author = "ChemE-as-Code process library, processes/penicillin-g-1"
    description = (
        "Fed-batch penicillin G fermentation of one 337 m3 vessel: biomass, carbon source, "
        "penicillin, dissolved oxygen and volume. Bajpai-Reuss structure; the kinetics are "
        "published or calibrated to the design's own batch, never measured on this plant. "
        "Time in hours. See process/workers/penicillin_fermenter.py and DESIGN.md D-059."
    )

    def __init__(self, **kwargs: object) -> None:
        super().__init__(**kwargs)

        # -- parameters (the defaults are the module's; an importer may override them) ---------
        kinetics = Kinetics()
        feed = Feed()
        self.internal_feed = True
        self.internal_kla = True
        self.mu_p = kinetics.mu_p
        self.mu_x = kinetics.mu_x
        self.m_s = kinetics.m_s
        self.y_xs = kinetics.y_xs
        self.y_ps = kinetics.y_ps
        self.o_sat = kinetics.o_sat
        self.kla_1_h = kinetics.kla
        self.x_0 = 1.0
        self.s_0 = 15.0
        self.p_0 = 0.0
        self.v_0 = feed.v_0

        # -- inputs ---------------------------------------------------------------------------
        self.feed_m3_h = 0.0

        # -- outputs --------------------------------------------------------------------------
        self.biomass_kg_m3 = self.x_0
        self.substrate_kg_m3 = self.s_0
        self.penicillin_kg_m3 = self.p_0
        self.oxygen_mol_m3 = kinetics.o_sat
        self.dissolved_oxygen_percent = 100.0
        self.volume_m3 = self.v_0
        self.our_mol_m3_h = 0.0
        self.oxygen_kmol_h = 0.0
        self.metabolic_heat_kw = 0.0
        self.penicillin_kg = 0.0
        self.biomass_kg = self.x_0 * self.v_0
        self.oxygen_uptake_kg = 0.0
        self.substrate_fed_kg = 0.0

        for name in ("internal_feed", "internal_kla"):
            self.register_variable(
                Boolean(name, causality=Fmi2Causality.parameter, variability=Fmi2Variability.fixed)
            )
        for name in ("mu_p", "mu_x", "m_s", "y_xs", "y_ps", "o_sat", "x_0", "s_0", "p_0", "v_0"):
            self.register_variable(
                Real(name, causality=Fmi2Causality.parameter, variability=Fmi2Variability.fixed)
            )
        self.register_variable(Real("feed_m3_h", causality=Fmi2Causality.input))
        self.register_variable(Real("kla_1_h", causality=Fmi2Causality.input))
        for name in (
            "biomass_kg_m3",
            "substrate_kg_m3",
            "penicillin_kg_m3",
            "oxygen_mol_m3",
            "dissolved_oxygen_percent",
            "volume_m3",
            "our_mol_m3_h",
            "oxygen_kmol_h",
            "metabolic_heat_kw",
            "penicillin_kg",
            "biomass_kg",
            "oxygen_uptake_kg",
            "substrate_fed_kg",
        ):
            self.register_variable(Real(name, causality=Fmi2Causality.output))

        self._batch: Batch | None = None
        self._state: tuple[float, float, float, float, float] = (0.0, 0.0, 0.0, 0.0, 1.0)

    # -- FMI -----------------------------------------------------------------------------------

    def enter_initialization_mode(self) -> bool:
        return True

    def exit_initialization_mode(self) -> bool:
        """Build the batch from the parameters as the master set them."""
        kinetics = Kinetics(
            **{
                **Kinetics().__dict__,
                "mu_p": self.mu_p,
                "mu_x": self.mu_x,
                "m_s": self.m_s,
                "y_xs": self.y_xs,
                "y_ps": self.y_ps,
                "o_sat": self.o_sat,
                "kla": self.kla_1_h,
            }
        )
        self._batch = Batch(
            x_0=self.x_0,
            s_0=self.s_0,
            p_0=self.p_0,
            o_0=self.o_sat,
            kinetics=kinetics,
            feed=Feed(v_0=self.v_0),
        )
        self._state = (self.x_0, self.s_0, self.p_0, self.o_sat, self.v_0)
        self._publish(0.0)
        return True

    def do_step(self, current_time: float, step_size: float) -> bool:
        """Integrate from *current_time* over *step_size* hours."""
        batch = self._batch
        if batch is None:
            return False
        kinetics = batch.kinetics
        if not self.internal_kla and self.kla_1_h != kinetics.kla:
            # A master driving kLa changes the stability limit with it.
            kinetics = Kinetics(**{**kinetics.__dict__, "kla": max(self.kla_1_h, 1e-6)})
            batch = Batch(
                x_0=batch.x_0,
                s_0=batch.s_0,
                p_0=batch.p_0,
                o_0=batch.o_0,
                kinetics=kinetics,
                feed=batch.feed,
            )
            self._batch = batch
        if step_size <= 0.0:
            return True

        limit = stable_step(kinetics)
        substeps = max(1, int(step_size / limit) + 1)
        h = step_size / substeps
        feed_override = None if self.internal_feed else max(self.feed_m3_h, 0.0)

        def rhs(t: float, y: tuple[float, float, float, float, float]):
            if feed_override is None:
                return derivatives(t, y, batch)
            # The same balance as `derivatives`, with the master's feed rate in place of the
            # policy's. It is written out rather than parameterised in the model module so that
            # the module stays the plain single-vessel batch: the FMU is the thing with a
            # boundary, and this is where that boundary is.
            x, s, p, o, v = y
            k = batch.kinetics
            x, s, o = max(x, 0.0), max(s, 0.0), max(o, 0.0)
            dilution = feed_override / v if v > 0.0 else 0.0
            mu = k.mu_x * s / (k.k_x * x + s + 1e-12) * o / (k.k_o + o + 1e-12)
            q_p = (
                k.mu_p
                * s
                / (k.k_p + s * (1.0 + s / k.k_i) + 1e-12)
                * o
                / (k.k_o + o + 1e-12)
            )
            growth, production, maintenance = mu * x, q_p * x, k.m_s * x
            our = (
                growth / k.y_xo + production / k.y_po + maintenance * (192.0 / 180.0)
            ) / M_O2
            return (
                growth - dilution * x,
                -growth / k.y_xs
                - production / k.y_ps
                - maintenance
                + dilution * (batch.feed.substrate_concentration - s),
                production - k.k_h * p - dilution * p,
                k.kla * (k.o_sat - o) - our - dilution * o,
                feed_override,
            )

        t = current_time
        for _ in range(substeps):
            y = self._state
            k1 = rhs(t, y)
            m1 = tuple(y[i] + 0.5 * h * k1[i] for i in range(5))
            k2 = rhs(t + 0.5 * h, m1)  # type: ignore[arg-type]
            m2 = tuple(y[i] + 0.5 * h * k2[i] for i in range(5))
            k3 = rhs(t + 0.5 * h, m2)  # type: ignore[arg-type]
            m3 = tuple(y[i] + h * k3[i] for i in range(5))
            k4 = rhs(t + h, m3)  # type: ignore[arg-type]
            self.oxygen_uptake_kg += oxygen_uptake(y, batch, t) * y[4] * M_O2 * h
            self.substrate_fed_kg += (
                (batch.feed.rate(t) if feed_override is None else feed_override)
                * batch.feed.substrate_concentration
                * h
            )
            self._state = tuple(  # type: ignore[assignment]
                y[i] + h / 6.0 * (k1[i] + 2.0 * k2[i] + 2.0 * k3[i] + k4[i]) for i in range(5)
            )
            t += h
        self._publish(t)
        return True

    def _publish(self, t: float) -> None:
        """Copy the state into the output variables."""
        batch = self._batch
        assert batch is not None
        x, s, p, o, v = self._state
        self.biomass_kg_m3 = x
        self.substrate_kg_m3 = s
        self.penicillin_kg_m3 = p
        self.oxygen_mol_m3 = o
        self.dissolved_oxygen_percent = 100.0 * o / batch.kinetics.o_sat
        self.volume_m3 = v
        self.our_mol_m3_h = oxygen_uptake(self._state, batch, t)
        self.oxygen_kmol_h = self.our_mol_m3_h * v / 1000.0
        self.metabolic_heat_kw = self.our_mol_m3_h * v * HEAT_PER_O2_KJ / 3600.0
        self.penicillin_kg = p * v
        self.biomass_kg = x * v
        if self.internal_feed:
            self.feed_m3_h = batch.feed.rate(t)
