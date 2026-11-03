# ACS Employment 2018 EDA

## Dataset overview

This descriptive analysis uses both registered local segments of the U.S. Census Bureau 2018 ACS 1-Year PUMS person file. The observation unit is a sampled person. The combined file has 3,214,539 records and 286 fields. The analysis reproduces the Folktables `ACSEmployment` target (`ESR == 1`) on all raw person records. It does not apply an age restriction or use `ACSEmploymentFiltered`.

Folktables selects a feature subset and supplies a prediction label and group field; the PUMS is the underlying broad person-record survey. Sources: [2018 Census PUMS data dictionary](https://www2.census.gov/programs-surveys/acs/tech_docs/pums/data_dict/PUMS_Data_Dictionary_2018.csv), [Census PUMS documentation](https://www.census.gov/programs-surveys/acs/microdata/documentation.html), and [Folktables task definition](https://github.com/socialfoundations/folktables/blob/main/folktables/acs.py).

## Data quality

The two segments have matching schemas. Age ranges from 0 to 96, with no missing or invalid age codes. There are no repeated person keys, no unexpected codes in the validated focal fields, and no missing person or replicate weights. No records were excluded.

There are 571,858 blank ESR fields (17.79%); all are under age 16. The Census dictionary defines ESR not-applicable code `b` for this age group, but the registered CSVs store these values blank; no literal `b` codes occur. There are 95,147 blank SCHL fields, all under age three; the dictionary's `bb` code is likewise not present literally. Under the benchmark transformation, blank ESR values map to zero. The blank SCHL group has zero positive labels, so its all-age outcome rate is not an education comparison.

## Target distribution

`ESR == 1` yields 1,468,287 positives: 45.68% unweighted and 47.01% person-weighted. The other 1,746,252 records map to zero: 54.32% unweighted and 52.99% weighted. The sample positive-to-negative count ratio is 1.189:1.

The target means ?civilian employed, at work.? ESR codes for other employment states, armed-forces employment, unemployment, and not-in-labor-force status are all zero under this binary transformation. Under-16 not-applicable records are also zero. Therefore the 47.01% all-record weighted value is benchmark-label prevalence, not an age-eligible employment rate.

## Demographic and intersectional findings

White-alone records are 76.84% of the sample and 72.17% of the person-weighted population estimate; Black-alone records are 9.65% and 12.74%. Female records are 51.02% of the sample and 50.77% weighted. Race-by-sex cells are retained; each has at least 999 records. Age representation uses Census-style bands, with single-year groups for ages 20 and 21. Small groups remain in results and are flagged at fewer than 100 records.

All-age weighted ESR==1 rates for selected race-by-sex cells are 55.66% for Asian-alone men (n=81,885) and 46.81% for Asian-alone women (n=92,368); Two-or-More-Races men are at 36.34% (n=49,955) and women at 35.15% (n=50,574). These all-record rates include age-composition differences and are not adjusted comparisons.

## Selected statistical relationships

Across race categories, all-age weighted rates range from 33.70% for Alaska Native alone (n=2,062) to 51.00% for Asian alone (n=174,253), a 17.31 percentage-point range. Rates are 43.39% for Black alone (n=310,237) and 35.75% for Two or More Races (n=100,529). By sex, the all-age rates are 43.88% for female and 50.23% for male records, a 6.34-point range.

The all-age weighted rate by disability status is 20.30% for records coded with a disability (n=471,042) and 51.01% without a disability (n=2,743,497). Citizenship categories also vary: U.S.-born records are at 44.94% (n=2,789,276), while naturalized citizens are at 59.79% (n=209,000). Both comparisons include children and unadjusted demographic composition.

For education, an age-eligible supplementary view uses AGEP >= 16. This contains 2,642,681 people, with 1,468,287 ESR==1 positives (55.56% unweighted; 58.65% weighted; 90% SDR MOE 0.059 points). Within it, weighted rates range from 28.59% for Grade 10 (n=70,118) to 73.92% for professional degree beyond a bachelor's degree (n=53,833), a 45.33-point range. This age restriction removes under-16 target zeros and under-three SCHL blanks; it is not a replacement target and does not adjust for age within the eligible population or other characteristics.

## Geographic differences

Across states and DC, the all-age weighted rate ranges from 40.30% in West Virginia (n=18,066) to 53.37% in DC (n=5,740), a 13.08-point range. Among records age 16+, the range is 48.94% in West Virginia (n=15,241) to 65.61% in North Dakota (n=6,390), a 16.67-point range. Geographic estimates are descriptive and unadjusted for population composition or local labor-market conditions.

## Research observations

1. **Target scope changes the overall rate.** The weighted rate is 47.01% across all people and 58.65% among people age 16+. This 11.64-point difference is consistent with under-16 not-applicable ESR records being included as zero in the benchmark; it is not an estimate of an age effect.
2. **Race rates shift under the age restriction.** The all-age range is 33.70?51.00%; among people age 16+, it is 46.87?63.28%. Age composition could contribute, but race-specific age mix and other factors were not adjusted.
3. **Sex contrasts also change with scope.** The female-to-male weighted-rate range is 6.34 points across all records and 9.05 points among people age 16+ (54.24% vs 63.29%). The difference remains descriptive and unadjusted.
4. **The age-eligible education categories vary.** The weighted range is 28.59?73.92%, with endpoint groups of 70,118 and 53,833 records. Education, age composition, disability, labor-force participation, and other characteristics are not controlled; this is not an education effect.
5. **Geographic rates remain variable.** The age-16+ state range is 16.67 points, from West Virginia to North Dakota. Local labor-market and demographic composition are possible factors for follow-up, not explanations tested here.

## Limitations and follow-up questions

All estimates are descriptive. There are no hypothesis tests, causal estimates, model outputs, or claims about discrimination. Point estimates use PWGTP. Standard errors and 90% margins of error use all 80 person replicate weights with Census SDR variance, `(4/80) * sum((replicate estimate - full estimate)^2)`; rate-difference errors are computed replicate-by-replicate. These uncertainty estimates address the supplied survey replicate design, not confounding or measurement error. Race-by-age and race-by-sex rates remain unadjusted; small subgroups are retained.

Follow-up questions include whether subgroup patterns persist under comparable age and geographic strata, how age-specific rates change within SCHL categories, and how survey uncertainty and target definition affect later model-evaluation choices. The local 2024 headers contain changes including ST/STATE, RELP/RELSHIPP, JWTR/JWTRNS, FRELP/FRELSHIPP, FJWTRP/FJWTRNSP, and FWKWP/FWKWNP; cross-year analysis remains deferred pending schema and coding validation.

The notebook used local registered files only. All-record and age-16+ group counts and positive counts reconcile to their respective totals; duplicate-key, exact target, missingness, code validation, and replicate-weight checks pass.
