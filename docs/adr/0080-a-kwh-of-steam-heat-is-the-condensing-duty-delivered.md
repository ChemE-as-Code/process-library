# 0080. A kWh of steam heat is the condensing duty delivered to the consumer

- **Status:** Proposed, 2027-01-01
- **Deciders:** the owner decided the basis (#1795, option 1: the condensing duty, with the condensate
  return stated); the return share and temperature are ASSUMED by the agent session that drafted this
  record and are for review
- **Scope:** the LCI pipeline: the entry `steam-heat` and the unit proxy `steam-heat-kwh` of
  `lci/mappings.yaml`, in the default build and in the open variant. The entry `steam` (kg, proxy
  `steam-mp`) and the steam markets of
  [ADR 0058](0058-steam-and-heat-follow-the-site-in-the-open-profile.md) do not change.

## Context

Datasets count steam in two ways. `steam` is a mass (kg); its proxy `steam-mp` takes the heat that
saturated steam at 11 bar(a) carries above make-up water at 15 °C, 2.717571 MJ/kg. `steam-heat` is the
heat a reboiler, heater or dryer receives (kWh), which is the duty of the flowsheet.

The proxy `steam-heat-kwh` converted 1 kWh to 3.6 MJ of `heat-from-steam`. Divided by 2.717571 MJ/kg, that
is 1.32 kg of steam. But a consumer gets only the latent heat of the steam, 1999.621 kJ/kg at 11 bar(a), so
it condenses 1.80 kg. The 3.6 MJ hold only if every kg of condensate reaches the boiler at its saturation
temperature, 184 °C: the lower bound. With all condensate drained the boiler adds 4.89 MJ, and 3.6 MJ is
about 26 % low (#1795 says about 27 %, with a rounded latent heat).

Options: give the proxy its own steam factor with a stated condensate return, or keep 3.6 MJ and state the
bias. The second was done on 2026-12-13 (a7ae2d272); the owner decided for the first.

## Decision

1. **A kWh of `steam-heat` is the condensing duty delivered to the consumer**, not the heat content of
   the steam above make-up water and not the fuel. Datasets keep their amounts: they already count the duty.
2. **Steam per kWh:** 3600 / (2780.648 - 781.028) = **1.800341 kg** of saturated steam at 11 bar(a), the
   library's MP condition, for every pressure level (the background does not distinguish them).
3. **Condensate return, ASSUMED: 80 % of the steam, at 90 °C** at the boiler house; the other 20 % is
   make-up water at 15 °C. No typical share for chemical plants was found in an open source. The
   U.S. DOE's Steam Tip Sheet 8 (DOE/GO-102012-3410, January 2012) gives 130 to 225 °F (54 to 107 °C) for
   most returned condensate, and one paper mill whose make-up fell from about 35 % of the steam to 14 to
   20 %.
4. **The make-up heat follows:** the feed water has 0.80 x 377.063 + 0.20 x 63.077 = 314.252 kJ/kg, the
   boiler adds 2466.396 kJ/kg, and 1 kWh of duty takes 1.800341 x 2.466396 = **4.440327 MJ** of
   `heat-from-steam`. The proxy's input carries this amount and its derivation;
   `tests/test_utilities.py` recomputes it.
5. **Both builds use the same factor.** The proxy links `heat-from-steam`, as `steam-mp` does: the
   licensed European activity in the default build, the steam market of the site in the open variant.
   `lci/open/steam.yaml` stays per MJ of boiler heat and needs no change.
6. **Steam that is not returned** (injected into a process, or stripping steam) is counted by mass as
   `steam`, not as `steam-heat`.

Enthalpies: IAPWS-95 through CoolProp 8.2.0.

## Consequences

- Every direct `steam-heat` input grows by 23.3 % (4.440327 / 3.6). In the default build 325 activities
  of 193 processes have one. Their kWh do not change, nor do the benchmarks, which read foreground amounts.
- GWP100 (IPCC AR6) of the open variant at its default locations, this change only, from
  `*-lcia-results.csv` of the two builds. 927 of 1710 activities move by more than 0.005 %: 681 by more
  than 1 %, 405 by more than 5 %, 111 by more than 10 %.

  | Activity | before | after | change |
  | --- | --- | --- | --- |
  | `steam-heat-kwh`, per kWh | 0.2734 | 0.3372 | +23.3 % |
  | hda-1, benzene, per kg | 1.048 | 1.089 | +3.9 % |
  | nitric-acid-1, acid, per kg | 0.76764 | 0.76765 | +0.002 % |
  | chlor-alkali-1, chlorine, per kg | 0.5380 | 0.5544 | +3.0 % |
  | soda-ash-1, soda ash, per kg | 1.010 | 1.053 | +4.3 % |
  | Tier-0 `potassium-hydroxide-kcl-electrolysis`, per kg | 0.7884 | 0.8446 | +7.1 % |
  | Tier-0 `r134a-from-ethylene-chlorine-hf`, per kg | 3.278 | 3.476 | +6.1 % |
  | Tier-0 `ferric-chloride-scrap-iron-chlorine`, per kg | 0.3668 | 0.3776 | +3.0 % |
  | Tier-0 `sodium-sulfite-soda-ash-sulfur-dioxide`, per kg | 1.594 | 1.695 | +6.3 % |
  | Tier-0 `carbon-dioxide-liquid-capture-liquefaction`, per kg | 0.3734 | 0.4380 | +17.3 % |
  | Tier-0 `sodium-chloride-brine-solution-mining`, per kg | 0.005025 | 0.005034 | +0.2 % |
  | Tier-0 `zeolite-a-from-alumina-sodium-hydroxide-silica`, per kg | 0.8985 | 0.9277 | +3.3 % |

  The largest change of a plant product is carbon-capture-1, +18.9 %.
- The return share is one value for all consumers. Between no return and 100 % at 90 °C the factor is 4.89
  to 4.33 MJ, so the assumption matters less than the basis did. A site with a better return is
  overestimated, by at most 23 %.
- LP steam has more latent heat per kg and HP steam less; one MP factor serves all levels.
- Condensate pumping, flash steam recovery, distribution loss and the treatment of drained condensate are
  not counted.
- Open follow-ups: some open activities link `heat-from-steam` directly in MJ with a delivered heat
  times 3.6 (for example in `lci/open/fibres-textiles.yaml`), and so stay on the old lower bound; a
  consumer of injected steam that is mapped to `steam-heat` (its mapping says so) belongs on `steam`.
- Reports written before this record (`reports/annual-2025/`, the results quoted in
  `docs/open-coverage.md`) keep the old basis.

## Evidence

#1795, found in the review of #1794; a7ae2d272 (the basis stated, factor unchanged);
`lci/mappings.yaml` (`steam-heat`, `steam-heat-kwh`);
`tests/test_utilities.py::test_a_kwh_of_steam_heat_is_condensing_duty_with_the_stated_condensate_return`;
U.S. DOE, Steam Tip Sheet 8, *Return Condensate to the Boiler*,
<https://www.energy.gov/sites/prod/files/2014/05/f16/steam8_boiler.pdf> (read 2027-01-01).
