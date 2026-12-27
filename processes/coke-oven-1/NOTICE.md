# Notice

The coal analysis of this design and some figures of its coking are taken from

> M. Ściążko, B. Mertas, L. Kosyrczyk, A. Sobolewski (2020), Energies 13:4953,
> https://doi.org/10.3390/en13184953

which is licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).

What is taken (DESIGN.md D-003, D-004, D-007):
- the ultimate analyses, moisture, ash and net calorific values of nine coals (their Table 2) and
  the shares of these coals in one industrial blend (Table 6);
- the average final coke temperature and gas temperature of the industrial oven (section 4.4) and
  the moisture of the charge (Table 3);
- as cross-checks only: the measured yields of the blend (Table 7), the heat of reaction (Table 8)
  and the heat carried by the products.

Changes made:
- the coal analyses are mixed by the blend shares, brought to the dry basis and normalised to 1;
  this gives one blend analysis that the paper does not print in this form;
- the yields of the model are ASSUMED element shares, not the paper's yields.

The paper's tables and figures are not redistributed.

Single figures from the EU Iron and Steel BREF (JRC, EUR 25521 EN) and US EPA AP-42 section 12.2
are used as facts, in our own form, each with its table cited; no table, figure or text is copied.

The enthalpies in `scripts/balance.py` are calculated from the NASA Glenn data files shipped with
Cantera (BSD licence).
