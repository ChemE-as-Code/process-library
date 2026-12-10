# Narrative: thiamine-1

Thiamine chloride hydrochloride is made in ten blocks (BFD, `process/BFD.xml`; PFD, `process/PFD.xml`, 40 steps).
The values are in `process/flowsheet.yaml` and printed by `cheme process streams`.

**Pyrimidine part.** APN: acrylonitrile reacts with liquid ammonia (25 mol per mol) at 50 C and 18 MPa over an acidic ion exchanger;
the ammonia is flashed off and recycled, the 3-aminopropionitrile distilled from its bis-adduct (residue to incineration).
FORM: methyl formate (2.4 mol per mol) and sodium methoxide in methanol make the sodium enolate; methyl formate and methanol are recovered
(the methanol leaves as a co-product). ENAM: the enolate is run into water with 2-chloroaniline and hydrochloric acid at pH about 1.3; the
2-chlorophenyl enamine crystallises and is filtered; the acidic filtrate is neutralised and its 2-chloroaniline recovered.
PYR: acetamidine is freed from its hydrochloride with methoxide (the sodium chloride filtered), the enamine added (2 mol per mol), the
formylaminomethylpyrimidine precipitated with 3-pentanone; the filtrate gives back methanol, 3-pentanone and 2-chloroaniline.
GDA: aqueous sodium hydroxide in butanol hydrolyses the formyl group; the butanol phase is evaporated to the Grewe diamine, the aqueous phase
(sodium formate) goes to treatment.

**Side chain.** CK: acetylbutyrolactone is chlorinated with chlorine; the HCl gas is absorbed to 33 wt% acid and used in the ENAM and THIA blocks;
the chlorolactone is opened in aqueous acetic acid at 140 C (CO2 vented), the acid recovered, the residue quenched with caustic soda and the
3-chloro-4-oxopentyl acetate extracted into ethyl acetate and distilled.

**Thiazole and salt.** THIA: the diamine, carbon disulfide (1.3 mol) and the chloroketone (1.2 mol) in ethanol give the dithiocarbamate
hydrochloride (filtered); HCl cyclises it, caustic soda to pH 7 hydrolyses and neutralises, thiothiamine is filtered. OXID: hydrogen peroxide
oxidises it to thiamine hydrogen sulfate (the thione's sulfur leaves as sulfate), filtered. SALT: ethanolic HCl makes the chloride hydrochloride,
filtered, vacuum-dried. SOLV: the ethanol of the filtrates is recovered and distributed.

Recycles: ammonia, methyl formate, 2-chloroaniline, 3-pentanone, butanol, acetic acid and water, ethyl acetate, carbon disulfide, ethanol.
