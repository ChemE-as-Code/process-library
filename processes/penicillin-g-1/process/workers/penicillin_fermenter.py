"""A dynamic model of the fed-batch penicillin G fermentation of R-201A..J (D-059).

The plant's process model has no kinetics: `process/reactions.yaml` represents the 230 h batch
by four net conversions calibrated to the industrial records (limit L-4), which gives the right
quantities per batch and no time in them. A cooling duty of 13 456 kW, an oxygen uptake of
54 097 kg and 55.6 kWh of chilled water per kg of product are then averages over a batch whose
oxygen demand is not flat: the chiller, the air compressors and the fermenter coil are sized by
its peak. This module integrates the batch so that the profile exists.

What it is
----------
An unstructured kinetic model of one vessel: biomass, carbon source, penicillin, dissolved
oxygen and broth volume, five states, integrated with a fixed-step Runge-Kutta 4. The structure
is the one Bajpai and Reuss published (J. Chem. Technol. Biotechnol. 30, 332-344, 1980,
doi:10.1002/jctb.503300140): Contois growth limited by the carbon source and by oxygen,
penicillin formation inhibited by excess substrate, substrate split over growth, product and
maintenance in the Herbert-Pirt form, and first-order hydrolysis of the penicillin already
formed. We implement it ourselves from that structure; no code, table or figure is taken from a
publication (CLAUDE.md).

Where the numbers come from is stated per parameter below, and each is one of three kinds:
  SOURCED     a published value, with the publication;
  CALIBRATED  fitted here to this plant's own batch quantities (process/design-basis.yaml and
              `cheme process fermenter`), with what it was fitted to;
  ASSUMED     chosen here, with the reason.
None of them is measured on this plant, which does not exist. The model is a representation of
the design's own quantities in time, not evidence about a real fermentation.

What it is not
--------------
Not a morphologically structured model (no hyphal compartments, no fragmentation), no pH or
temperature dynamics (the loops hold 298 K and pH 6.5, and the model assumes they succeed), no
viscosity or mixing-time effect on kLa, no contamination, no strain degeneration, no CO2
inhibition, no oil hydrolysis kinetics: the soybean oil's carbon enters as an equivalent of the
carbon source, which is why the effective feed is stronger than the 50 wt% glucose syrup
(D-059). None of this is published for this strain (L-4), and nothing here changes that.

Running it
----------
    cheme run process/workers/penicillin_fermenter.py --csv build/fermenter.csv

prints the batch summary and writes the trajectory. `--help` lists the overrides. The module is
also written to core's project-worker request/response contract (`run_worker`, ADR 0072), so
that `cheme process simulate` can run it once core registers an adapter that accepts a
project-defined dynamic model of this kind (core#552, OI-34); nothing in the repository runs that
path today, and no value in `process/flowsheet.yaml` comes from this module.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from dataclasses import dataclass, field
from pathlib import Path

#: Molar mass of oxygen, kg/mol.
M_O2 = 0.032
#: Oxygen for the complete oxidation of the carbon source, kg O2 per kg of glucose equivalent
#: (C6H12O6 + 6 O2 -> 6 CO2 + 6 H2O: 192/180). Maintenance is taken as complete oxidation.
O2_PER_SUBSTRATE = 192.0 / 180.0


@dataclass(frozen=True)
class Kinetics:
    """The kinetic and yield parameters of one vessel. Concentrations in kg/m3 (= g/L), oxygen
    in mol/m3 (= mmol/L), time in h."""

    # -- growth (Contois in the carbon source, Monod in oxygen) --------------------------------
    #: SOURCED highest specific growth rate, 1/h. Rodrigues, Zaiat & Maciel Filho, Braz. J.
    #: Chem. Eng. 16(1), 1999, doi:10.1590/S0104-66321999000100005, Table 1 ("true values").
    mu_x: float = 0.11
    #: SOURCED Contois constant, kg substrate per kg biomass (same table). Growth slows as the
    #: broth thickens, which is why Contois and not Monod: at 40 kg/m3 of cells the half-rate
    #: substrate concentration is 0.24 kg/m3, not 0.006.
    k_x: float = 0.006
    #: ASSUMED oxygen half-saturation, mol/m3. Taken as 10 % of the saturation concentration in
    #: air at the broth's 298 K and 190 kPa(a) (0.509 mol/m3, `cheme process fermenter`), which
    #: is the dissolved-oxygen limit the design basis already works to (D-006). Not published
    #: for this strain; it only matters if the transfer fails, and here it does not.
    k_o: float = 0.0509

    # -- penicillin formation (substrate-inhibited) and hydrolysis -----------------------------
    #: CALIBRATED specific production rate, 1/h, fitted to the design's titre of 32 kg/m3 at
    #: 230 h (process/design-basis.yaml; `cheme run process/workers/penicillin_fermenter.py
    #: --fit-mu-p 32` reproduces it). The published value of the same structure is 0.00506 1/h
    #: (Rodrigues et al. 1999, Table 1), and on this feed policy it gives 13.4 kg/m3 -- 42 % of
    #: the design's titre -- while reproducing the design's biomass to 0.2 % (42.8 against
    #: 45 kg/m3, 10 380 against 10 402 kg). Against a hydrolysis constant of 0.01 1/h the titre
    #: is a balance and not an integral, so 32 kg/m3 takes a strain 2.85 times as productive as
    #: that laboratory one. Whether the industrial strains behind SRC-1 and SRC-2 are is not
    #: published; this number says what the design's titre demands of them.
    mu_p: float = 0.01442
    #: SOURCED saturation constant of production, kg/m3 (Rodrigues et al. 1999, nomenclature).
    k_p: float = 0.0001
    #: SOURCED inhibition constant of production, kg/m3 (same, printed there as 0.1 g2/l2; in
    #: the denominator S + S^2/Ki it has to be a concentration, and 0.1 kg/m3 is the value the
    #: same model is reproduced with elsewhere). ASSUMED unit reading.
    k_i: float = 0.1
    #: SOURCED first-order hydrolysis of the penicillin in the broth, 1/h (same, nomenclature).
    #: This is what makes the titre a balance and not an integral: at 32 kg/m3 it destroys
    #: 0.32 kg/(m3 h), which is most of what is formed.
    k_h: float = 0.01

    # -- substrate (Herbert-Pirt: growth, product, maintenance) --------------------------------
    #: SOURCED biomass yield on the carbon source, kg/kg (Rodrigues et al. 1999, Table 1).
    y_xs: float = 0.47
    #: ASSUMED product yield on the carbon source, kg/kg. The same table prints 1.20 g/g, which
    #: cannot be a mass yield of penicillin on glucose (the paper carries penicillin in IU/mL,
    #: 1595 IU = 1 mg, so its yield is not on a mass basis). 0.90 kg/kg is the stoichiometric
    #: ceiling the plant's own reaction set works to (process/reactions.yaml, D-005).
    y_ps: float = 0.90
    #: SOURCED maintenance coefficient, kg substrate per kg biomass per h (Rodrigues et al.
    #: 1999, nomenclature, printed g/g.l). The plant's own batch implies 0.034 by the same
    #: split (49 030 kg of 75 260 kg to maintenance, `cheme process fermenter`), so the
    #: published value stands without fitting: the agreement is a check, not a calibration.
    m_s: float = 0.029

    # -- oxygen --------------------------------------------------------------------------------
    #: SOURCED biomass yield on oxygen, kg/kg (Rodrigues et al. 1999, Table 1).
    y_xo: float = 1.72
    #: ASSUMED product yield on oxygen, kg/kg. Benzylpenicillin's own oxygen demand is not
    #: published apart from the growth's (L-7); 1.2 kg/kg is taken from the plant's reaction
    #: set, where the product reaction carries 0.83 kg of O2 per kg of penicillin (D-005).
    y_po: float = 1.20
    #: Oxygen for maintenance follows from `m_s` by complete oxidation (no separate parameter).

    # -- transfer and the gas side --------------------------------------------------------------
    #: ASSUMED volumetric transfer coefficient, 1/h, the declared design value of the vessel
    #: (D-006; `cheme process fermenter` reports 112.2 1/h as the peak requirement against it).
    #: Held constant over the batch: its fall as the broth thickens is not modelled (L-4).
    kla: float = 350.0
    #: Saturation concentration of oxygen in the broth, mol/m3, at 298 K and 190 kPa(a) with the
    #: inlet gas (`cheme process fermenter`). SOURCED from the plant's own check.
    o_sat: float = 0.5088


@dataclass(frozen=True)
class Feed:
    """The fed-batch feed policy of one vessel, ASSUMED throughout (D-059).

    The plant has no feed profile: the design basis gives a batch's total carbon source and the
    volume it starts and ends at, and nothing in between. The profile below is the usual one --
    an exponential feed while the cells grow, a constant feed once the vessel is making
    penicillin -- with its two rates set so that the batch ends at the design's volume with the
    design's carbon fed. What the profile is worth is bounded by that: it reproduces the
    design's quantities, it is not a feed strategy anyone has run.
    """

    #: Charge volume at inoculation, m3 (process/design-basis.yaml).
    v_0: float = 170.0
    #: Volume at harvest, m3 (process/design-basis.yaml).
    v_end: float = 242.5
    #: Batch time from inoculation to harvest, h (process/design-basis.yaml).
    t_end: float = 230.0
    #: Where the exponential growth feed gives way to the constant production feed, h. ASSUMED
    #: at a fifth of the batch: long enough to grow the biomass the design harvests, short
    #: enough to leave the vessel in production for the rest.
    t_switch: float = 46.0
    #: Carbon source fed over the batch, kg of glucose equivalent (`cheme process fermenter`:
    #: 75 260 kg, of which 49 030 kg goes to maintenance).
    substrate_total: float = 75260.0
    #: Specific growth rate the exponential phase feeds for, 1/h. ASSUMED below `mu_x` so that
    #: the feed and not the kinetics sets the growth: a fed-batch is run substrate-limited.
    mu_feed: float = 0.055
    #: Fraction of the fed volume delivered in the growth phase. ASSUMED; with `mu_feed` it
    #: fixes the exponential's scale.
    growth_share: float = 0.12

    @property
    def substrate_concentration(self) -> float:
        """The effective carbon source concentration of the feed, kg/m3.

        75 260 kg in the 72.5 m3 the vessel gains is 1038 kg/m3, which no glucose syrup is: a
        50 wt% syrup is about 615 kg/m3. The difference is the soybean oil, whose carbon the
        design counts as carbon source (5.83 kg of glucose and 3.5 to 7 m3 of oil per batch,
        D-005/D-006) and which this model carries as a glucose equivalent in the same stream.
        ASSUMED lumping; the oil's own hydrolysis and uptake are not modelled.
        """
        return self.substrate_total / (self.v_end - self.v_0)

    def rate(self, t: float) -> float:
        """Feed rate at time *t*, m3/h."""
        if t < 0.0 or t > self.t_end:
            return 0.0
        added = self.v_end - self.v_0
        if t <= self.t_switch:
            # F = F0 exp(mu t), scaled so that the phase delivers growth_share of the volume
            scale = added * self.growth_share * self.mu_feed / math.expm1(self.mu_feed * self.t_switch)
            return scale * math.exp(self.mu_feed * t)
        return added * (1.0 - self.growth_share) / (self.t_end - self.t_switch)


@dataclass
class Batch:
    """One vessel's charge at inoculation, ASSUMED (D-059): the seed train's transfer is
    `process/recipe.yaml`, which gives its volume but no cell density."""

    #: Biomass at inoculation, kg/m3. ASSUMED: the seed stage transfers about a tenth of the
    #: charge at the density a seed fermenter reaches, which puts the fermenter at order 1.
    x_0: float = 1.0
    #: Carbon source at inoculation, kg/m3. ASSUMED: the batch medium's sugar, consumed in the
    #: first hours before the feed takes over.
    s_0: float = 15.0
    #: Penicillin at inoculation, kg/m3: none.
    p_0: float = 0.0
    #: Dissolved oxygen at inoculation, mol/m3: the broth is saturated with air before the seed
    #: goes in.
    o_0: float = 0.5088
    kinetics: Kinetics = field(default_factory=Kinetics)
    feed: Feed = field(default_factory=Feed)


def derivatives(t: float, y: tuple[float, float, float, float, float], batch: Batch) -> tuple[float, ...]:
    """The right-hand side: d/dt of (X, S, P, O, V) in kg/m3, mol/m3 and m3 per hour."""
    x, s, p, o, v = y
    k = batch.kinetics
    x = max(x, 0.0)
    s = max(s, 0.0)
    o = max(o, 0.0)
    f = batch.feed.rate(t)
    dilution = f / v if v > 0.0 else 0.0

    # Growth: Contois in the carbon source (the thicker the broth, the more substrate a given
    # rate needs), Monod in dissolved oxygen.
    mu = k.mu_x * s / (k.k_x * x + s + 1e-12) * o / (k.k_o + o + 1e-12)
    # Production: inhibited by excess substrate, so it runs in the fed phase and not in the
    # batch phase, which is what the feed policy is for.
    q_p = k.mu_p * s / (k.k_p + s * (1.0 + s / k.k_i) + 1e-12) * o / (k.k_o + o + 1e-12)

    growth = mu * x
    production = q_p * x
    maintenance = k.m_s * x

    dx = growth - dilution * x
    dp = production - k.k_h * p - dilution * p
    ds = (
        -growth / k.y_xs
        - production / k.y_ps
        - maintenance
        + dilution * (batch.feed.substrate_concentration - s)
    )
    our = (growth / k.y_xo + production / k.y_po + maintenance * O2_PER_SUBSTRATE) / M_O2
    do = k.kla * (k.o_sat - o) - our - dilution * o
    return dx, ds, dp, do, f


def oxygen_uptake(y: tuple[float, float, float, float, float], batch: Batch, t: float) -> float:
    """The oxygen uptake rate at a state, mol/(m3 h) (= mmol/(L h))."""
    x, s, p, o, _ = y
    k = batch.kinetics
    mu = k.mu_x * max(s, 0.0) / (k.k_x * max(x, 0.0) + max(s, 0.0) + 1e-12) * max(o, 0.0) / (k.k_o + max(o, 0.0) + 1e-12)
    q_p = k.mu_p * max(s, 0.0) / (k.k_p + max(s, 0.0) * (1.0 + max(s, 0.0) / k.k_i) + 1e-12) * max(o, 0.0) / (k.k_o + max(o, 0.0) + 1e-12)
    return (mu * x / k.y_xo + q_p * x / k.y_po + k.m_s * x * O2_PER_SUBSTRATE) / M_O2


def stable_step(kinetics: Kinetics) -> float:
    """The largest step this explicit integrator is stable at, h.

    The fast mode is the oxygen transfer, eigenvalue -kLa: Runge-Kutta 4 is stable on a real
    eigenvalue while |lambda| h < 2.785. Two thirds of that is the limit used here. Above it the
    oxygen state oscillates instead of settling, which starves the growth and production terms
    of their oxygen factor and quietly changes the answer rather than failing.
    """
    return 1.85 / kinetics.kla


def simulate(batch: Batch, step_h: float = 0.002, sample_h: float = 1.0) -> list[dict[str, float]]:
    """Integrate the batch with Runge-Kutta 4 at *step_h*, sampling every *sample_h* hours.

    A fixed step, because the model has one fast mode (oxygen transfer, 1/kLa = 10 s) and the
    rest are hours: 0.002 h = 7.2 s keeps the explicit integrator well inside its stability
    bound for kLa = 350 1/h (kLa*h = 0.7) and the whole 230 h batch runs in seconds. An
    adaptive solver would need scipy, which the worker interpreter is not promised to have.
    """
    limit = stable_step(batch.kinetics)
    if step_h > limit:
        raise ValueError(
            f"step {step_h} h is above the stability limit {limit:.4f} h for kLa = "
            f"{batch.kinetics.kla} 1/h: the oxygen state would oscillate, not settle"
        )
    y = (batch.x_0, batch.s_0, batch.p_0, batch.o_0, batch.feed.v_0)
    t = 0.0
    rows: list[dict[str, float]] = []
    o2_total = 0.0  # kg of oxygen taken up
    fed_total = 0.0  # kg of carbon source fed
    steps = int(round(batch.feed.t_end / step_h))
    every = max(1, int(round(sample_h / step_h)))

    def record() -> None:
        x, s, p, o, v = y
        rows.append(
            {
                "time_h": t,
                "biomass_kg_m3": x,
                "substrate_kg_m3": s,
                "penicillin_kg_m3": p,
                "oxygen_mol_m3": o,
                "volume_m3": v,
                "dissolved_oxygen_percent_sat": 100.0 * o / batch.kinetics.o_sat,
                "our_mol_m3_h": oxygen_uptake(y, batch, t),
                "feed_m3_h": batch.feed.rate(t),
                "penicillin_kg": p * v,
                "biomass_kg": x * v,
                "oxygen_uptake_kg_cumulative": o2_total,
                "substrate_fed_kg_cumulative": fed_total,
            }
        )

    record()
    for n in range(steps):
        k1 = derivatives(t, y, batch)
        mid = tuple(y[i] + 0.5 * step_h * k1[i] for i in range(5))
        k2 = derivatives(t + 0.5 * step_h, mid, batch)  # type: ignore[arg-type]
        mid = tuple(y[i] + 0.5 * step_h * k2[i] for i in range(5))
        k3 = derivatives(t + 0.5 * step_h, mid, batch)  # type: ignore[arg-type]
        end = tuple(y[i] + step_h * k3[i] for i in range(5))
        k4 = derivatives(t + step_h, end, batch)  # type: ignore[arg-type]
        o2_total += oxygen_uptake(y, batch, t) * y[4] * M_O2 * step_h
        fed_total += batch.feed.rate(t) * batch.feed.substrate_concentration * step_h
        y = tuple(  # type: ignore[assignment]
            y[i] + step_h / 6.0 * (k1[i] + 2.0 * k2[i] + 2.0 * k3[i] + k4[i]) for i in range(5)
        )
        t = (n + 1) * step_h
        if (n + 1) % every == 0 or n == steps - 1:
            record()
    return rows


def summary(rows: list[dict[str, float]]) -> dict[str, float]:
    """What the batch delivered, for the comparison with the design basis."""
    last = rows[-1]
    peak = max(rows, key=lambda r: r["our_mol_m3_h"])
    mean_our = sum(r["our_mol_m3_h"] * r["volume_m3"] for r in rows) / sum(r["volume_m3"] for r in rows)
    return {
        "batch_time_h": last["time_h"],
        "volume_m3": last["volume_m3"],
        "penicillin_kg_m3": last["penicillin_kg_m3"],
        "penicillin_kg": last["penicillin_kg"],
        "biomass_kg_m3": last["biomass_kg_m3"],
        "biomass_kg": last["biomass_kg"],
        "substrate_fed_kg": last["substrate_fed_kg_cumulative"],
        "residual_substrate_kg_m3": last["substrate_kg_m3"],
        "oxygen_uptake_kg": last["oxygen_uptake_kg_cumulative"],
        "our_peak_mol_m3_h": peak["our_mol_m3_h"],
        "our_peak_time_h": peak["time_h"],
        "our_mean_mol_m3_h": mean_our,
        "our_peak_over_mean": peak["our_mol_m3_h"] / mean_our if mean_our else 0.0,
        "oxygen_peak_kmol_h": peak["our_mol_m3_h"] * peak["volume_m3"] / 1000.0,
        "dissolved_oxygen_min_percent": min(r["dissolved_oxygen_percent_sat"] for r in rows),
        # The metabolic heat on the oxygen taken up, at the 460 kJ/mol of D-009 (SRC-11).
        "metabolic_heat_peak_kw": peak["our_mol_m3_h"] * peak["volume_m3"] * 460.0 / 3600.0,
        "metabolic_heat_batch_gj": last["oxygen_uptake_kg_cumulative"] / M_O2 * 460.0 / 1e6,
    }


def fit_mu_p(target_titre: float, batch: Batch, step_h: float = 0.002) -> float:
    """The `mu_p` that ends the batch at *target_titre* kg/m3 (bisection to 1e-6 1/h).

    This is the one parameter calibrated to the plant rather than taken from a publication; the
    function is here so that the calibration can be rerun rather than believed. It integrates at
    the same step as the batch itself: a coarser one is cheaper but unstable in the oxygen state
    (`stable_step`), and an unstable oxygen state suppresses production, so the fit would come
    back high -- 0.0279 1/h at a step of 0.01 h against 0.0144 at 0.002 h.
    """
    low, high = 0.0, 0.1
    for _ in range(25):
        mid = 0.5 * (low + high)
        trial = Batch(
            x_0=batch.x_0,
            s_0=batch.s_0,
            p_0=batch.p_0,
            o_0=batch.o_0,
            kinetics=Kinetics(**{**batch.kinetics.__dict__, "mu_p": mid}),
            feed=batch.feed,
        )
        titre = simulate(trial, step_h=step_h, sample_h=batch.feed.t_end)[-1]["penicillin_kg_m3"]
        if titre < target_titre:
            low = mid
        else:
            high = mid
        if high - low < 1e-6:
            break
    return 0.5 * (low + high)


# -- core's project-worker contract (ADR 0072) ----------------------------------------------


def run_worker(request_path: Path, response_path: Path) -> int:
    """Run one case from a `WorkerRequest` JSON and write a `cheme/adapter-result/v2` response.

    Dynamic mode only. The trajectory goes to the request's evidence folder as CSV with its
    sha256, as `cheme/trajectory/v1` requires, and the final row is the instantaneous snapshot
    the streams' values are taken from. Core decides whether the result is accepted; this
    function never claims that.
    """
    import hashlib

    request = json.loads(request_path.read_text(encoding="utf-8"))
    options = (request.get("configuration") or {}).get("options") or {}
    batch = Batch(feed=Feed(**{k: v for k, v in options.items() if k in Feed.__annotations__}))
    mode = request.get("mode")
    if mode != "dynamic":
        response_path.write_text(
            json.dumps(
                {
                    "schema": "cheme/adapter-result/v2",
                    "case": request.get("case"),
                    "status": "refused",
                    "messages": [f"This model runs in dynamic mode only, not {mode!r}."],
                },
                indent=1,
            ),
            encoding="utf-8",
        )
        return 2

    rows = simulate(batch)
    result = summary(rows)
    evidence = Path(request.get("evidence") or response_path.parent)
    evidence.mkdir(parents=True, exist_ok=True)
    columns = list(rows[0])
    csv_path = evidence / "fermenter-trajectory.csv"
    csv_path.write_text(
        ",".join(columns) + "\n" + "".join(",".join(f"{r[c]:.6g}" for c in columns) + "\n" for r in rows),
        encoding="utf-8",
        newline="\n",
    )
    response_path.write_text(
        json.dumps(
            {
                "schema": "cheme/adapter-result/v2",
                "case": request.get("case"),
                "status": "completed",
                "solver": {
                    "name": "penicillin_fermenter.py (Bajpai-Reuss structure)",
                    "version": "1",
                    "method": "Runge-Kutta 4, fixed step 0.002 h",
                },
                "outcome": {
                    "mode": "dynamic",
                    "convergence": "not-applicable",
                    "integration": {
                        "start": 0,
                        "requested_end": batch.feed.t_end,
                        "achieved_end": rows[-1]["time_h"],
                        "time_unit": "h",
                        "completed": True,
                    },
                    "steady_state": {"state": "not-evaluated"},
                },
                "streams": [
                    {
                        "id": "harvest",
                        "values": {
                            "penicillin": {"value": result["penicillin_kg_m3"], "unit": "kg/m3"},
                            "biomass": {"value": result["biomass_kg_m3"], "unit": "kg/m3"},
                            "substrate": {"value": result["residual_substrate_kg_m3"], "unit": "kg/m3"},
                        },
                        "filled": [],
                    }
                ],
                "trajectories": [
                    {
                        "schema": "cheme/trajectory/v1",
                        "path": csv_path.name,
                        "format": "csv",
                        "sha256": hashlib.sha256(csv_path.read_bytes()).hexdigest(),
                        "time_variable": "time_h",
                        "time_unit": "h",
                        "start": 0,
                        "end": rows[-1]["time_h"],
                        "variables": [
                            {"name": c, "unit": _UNITS.get(c, "1")} for c in columns if c != "time_h"
                        ],
                        "final_snapshot": {
                            "time": rows[-1]["time_h"],
                            "selection": "last-row",
                            "interpretation": "instantaneous",
                        },
                    }
                ],
                "messages": [
                    f"Peak oxygen uptake {result['our_peak_mol_m3_h']:.1f} mol/(m3 h) at "
                    f"{result['our_peak_time_h']:.0f} h, {result['our_peak_over_mean']:.2f} times the mean."
                ],
                "findings": [],
            },
            indent=1,
        ),
        encoding="utf-8",
    )
    return 0


_UNITS = {
    "biomass_kg_m3": "kg/m3",
    "substrate_kg_m3": "kg/m3",
    "penicillin_kg_m3": "kg/m3",
    "oxygen_mol_m3": "mol/m3",
    "volume_m3": "m3",
    "dissolved_oxygen_percent_sat": "%",
    "our_mol_m3_h": "mol/(m3 h)",
    "feed_m3_h": "m3/h",
    "penicillin_kg": "kg",
    "biomass_kg": "kg",
    "oxygen_uptake_kg_cumulative": "kg",
    "substrate_fed_kg_cumulative": "kg",
}

#: What the design basis and `cheme process fermenter` say about the same batch, for the
#: comparison the summary prints. Every one of these is the design's own number.
DESIGN = {
    "penicillin_kg_m3": 32.0,
    "penicillin_kg": 7760.0,
    "biomass_kg_m3": 45.0,
    "biomass_kg": 10402.0,
    "substrate_fed_kg": 75260.0,
    "oxygen_uptake_kg": 54097.0,
    "our_peak_mol_m3_h": 43.92,
    "our_mean_mol_m3_h": 33.77,
    "metabolic_heat_batch_gj": 777.7,
}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--csv", type=Path, help="write the trajectory here (build/ only)")
    parser.add_argument("--step", type=float, default=0.002, help="integration step, h")
    parser.add_argument("--sample", type=float, default=1.0, help="sampling interval, h")
    parser.add_argument("--mu-p", type=float, help="override the calibrated specific production rate, 1/h")
    parser.add_argument("--fit-mu-p", type=float, metavar="TITRE", help="fit mu_p to this titre, kg/m3, and print it")
    parser.add_argument("--worker", nargs=2, metavar=("REQUEST", "RESPONSE"), help="run core's project-worker contract")
    args = parser.parse_args(argv)

    if args.worker:
        return run_worker(Path(args.worker[0]), Path(args.worker[1]))

    batch = Batch()
    if args.mu_p is not None:
        batch = Batch(kinetics=Kinetics(**{**Kinetics().__dict__, "mu_p": args.mu_p}))
    if args.fit_mu_p is not None:
        fitted = fit_mu_p(args.fit_mu_p, batch)
        print(f"mu_p = {fitted:.5f} 1/h for a titre of {args.fit_mu_p} kg/m3")
        batch = Batch(kinetics=Kinetics(**{**batch.kinetics.__dict__, "mu_p": fitted}))

    rows = simulate(batch, step_h=args.step, sample_h=args.sample)
    result = summary(rows)
    print("Fed-batch penicillin G, one vessel (D-059; ASSUMED feed policy, kinetics not measured)")
    print(f"{'':34} {'model':>12} {'design':>12}  {'':>8}")
    for key, label, unit in (
        ("batch_time_h", "batch time", "h"),
        ("volume_m3", "volume at harvest", "m3"),
        ("penicillin_kg_m3", "titre", "kg/m3"),
        ("penicillin_kg", "penicillin per batch", "kg"),
        ("biomass_kg_m3", "dry cells", "kg/m3"),
        ("biomass_kg", "dry cells per batch", "kg"),
        ("substrate_fed_kg", "carbon source fed", "kg"),
        ("residual_substrate_kg_m3", "residual substrate", "kg/m3"),
        ("oxygen_uptake_kg", "oxygen taken up", "kg"),
        ("our_peak_mol_m3_h", "OUR peak", "mol/(m3 h)"),
        ("our_mean_mol_m3_h", "OUR mean", "mol/(m3 h)"),
        ("our_peak_over_mean", "OUR peak / mean", "-"),
        ("oxygen_peak_kmol_h", "oxygen at the peak", "kmol/h"),
        ("dissolved_oxygen_min_percent", "dissolved oxygen, least", "% sat"),
        ("metabolic_heat_peak_kw", "metabolic heat at the peak", "kW"),
        ("metabolic_heat_batch_gj", "metabolic heat per batch", "GJ"),
    ):
        design = DESIGN.get(key)
        shown = f"{design:12.4g}" if design is not None else f"{'':>12}"
        print(f"{label:<28} {unit:>10} {result[key]:12.4g} {shown}")

    if args.csv:
        if not str(args.csv).startswith("build/"):
            print("--csv writes into build/ only (AGENTS.md)", file=sys.stderr)
            return 2
        args.csv.parent.mkdir(parents=True, exist_ok=True)
        columns = list(rows[0])
        args.csv.write_text(
            ",".join(columns) + "\n" + "".join(",".join(f"{r[c]:.6g}" for c in columns) + "\n" for r in rows),
            encoding="utf-8",
            newline="\n",
        )
        print(f"\nwrote {args.csv}: {len(rows)} rows, {len(columns)} columns")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
