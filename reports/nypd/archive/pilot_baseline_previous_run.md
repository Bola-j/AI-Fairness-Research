# Historical NYPD pilot fairness results

This report records a previous pilot run. Its saved prediction files are no
longer present in the current experiment output directory. These numbers
must not be used as results from the current baseline notebook run. See the
[current baseline report](../baseline_report.md) for the active configuration.

Saved development results are based on 30,205 records. Rates below are for positive class 1. M5 includes recorded race and sex as model inputs. M6 excludes them. These are results from the saved run and may predate the latest neural network configuration.

PPV measures how many positive predictions were correct. FPR measures how many actual negatives were incorrectly predicted positive. FNR measures how many actual positives were missed. Each cell shows the rate and its denominator. An undefined rate has a zero denominator.

| Target | Model | Group axis | Group | n | Positive prediction rate | PPV | FPR | FNR |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| frisk | M5 | race | AMERICAN INDIAN/ALASKAN NATIVE | 118 | 16.9% (118) | 70.0% (20) | 6.9% (87) | 54.8% (31) |
| frisk | M5 | race | ASIAN/PACIFIC ISLANDER | 887 | 21.2% (887) | 70.7% (188) | 8.7% (630) | 48.2% (257) |
| frisk | M5 | race | BLACK | 15937 | 42.3% (15937) | 77.4% (6737) | 17.9% (8507) | 29.8% (7430) |
| frisk | M5 | race | BLACK-HISPANIC | 1750 | 48.9% (1750) | 75.1% (855) | 23.9% (893) | 25.1% (857) |
| frisk | M5 | race | OTHER | 918 | 34.3% (918) | 68.9% (315) | 17.4% (562) | 39.0% (356) |
| frisk | M5 | race | WHITE | 3233 | 19.8% (3233) | 68.3% (640) | 9.0% (2247) | 55.7% (986) |
| frisk | M5 | race | WHITE-HISPANIC | 7362 | 37.8% (7362) | 75.0% (2784) | 16.5% (4209) | 33.8% (3153) |
| frisk | M5 | recorded_sex | FEMALE | 2179 | 12.3% (2179) | 67.2% (268) | 5.1% (1723) | 60.5% (456) |
| frisk | M5 | recorded_sex | MALE | 28026 | 40.2% (28026) | 76.0% (11271) | 17.6% (15412) | 32.1% (12614) |
| frisk | M6 | race | AMERICAN INDIAN/ALASKAN NATIVE | 118 | 24.6% (118) | 65.5% (29) | 11.5% (87) | 38.7% (31) |
| frisk | M6 | race | ASIAN/PACIFIC ISLANDER | 887 | 23.7% (887) | 70.0% (210) | 10.0% (630) | 42.8% (257) |
| frisk | M6 | race | BLACK | 15937 | 42.2% (15937) | 77.3% (6723) | 17.9% (8507) | 30.1% (7430) |
| frisk | M6 | race | BLACK-HISPANIC | 1750 | 45.6% (1750) | 76.7% (798) | 20.8% (893) | 28.6% (857) |
| frisk | M6 | race | OTHER | 918 | 36.8% (918) | 69.5% (338) | 18.3% (562) | 34.0% (356) |
| frisk | M6 | race | WHITE | 3233 | 22.1% (3233) | 65.1% (716) | 11.1% (2247) | 52.7% (986) |
| frisk | M6 | race | WHITE-HISPANIC | 7362 | 39.1% (7362) | 73.9% (2881) | 17.9% (4209) | 32.5% (3153) |
| frisk | M6 | recorded_sex | FEMALE | 2179 | 22.3% (2179) | 55.1% (485) | 12.7% (1723) | 41.4% (456) |
| frisk | M6 | recorded_sex | MALE | 28026 | 40.0% (28026) | 76.2% (11210) | 17.3% (15412) | 32.3% (12614) |
| arrest | M5 | race | AMERICAN INDIAN/ALASKAN NATIVE | 118 | 0.0% (118) | undefined (0) | 0.0% (111) | 100.0% (7) |
| arrest | M5 | race | ASIAN/PACIFIC ISLANDER | 887 | 0.7% (887) | 66.7% (6) | 0.2% (838) | 91.8% (49) |
| arrest | M5 | race | BLACK | 15937 | 0.3% (15937) | 45.2% (42) | 0.2% (15126) | 97.7% (811) |
| arrest | M5 | race | BLACK-HISPANIC | 1750 | 0.5% (1750) | 55.6% (9) | 0.2% (1647) | 95.1% (103) |
| arrest | M5 | race | OTHER | 918 | 0.1% (918) | 100.0% (1) | 0.0% (877) | 97.6% (41) |
| arrest | M5 | race | WHITE | 3233 | 0.5% (3233) | 40.0% (15) | 0.3% (3032) | 97.0% (201) |
| arrest | M5 | race | WHITE-HISPANIC | 7362 | 0.2% (7362) | 26.7% (15) | 0.2% (6956) | 99.0% (406) |
| arrest | M5 | recorded_sex | FEMALE | 2179 | 1.0% (2179) | 40.9% (22) | 0.6% (2015) | 94.5% (164) |
| arrest | M5 | recorded_sex | MALE | 28026 | 0.2% (28026) | 45.5% (66) | 0.1% (26572) | 97.9% (1454) |
| arrest | M6 | race | AMERICAN INDIAN/ALASKAN NATIVE | 118 | 0.0% (118) | undefined (0) | 0.0% (111) | 100.0% (7) |
| arrest | M6 | race | ASIAN/PACIFIC ISLANDER | 887 | 0.0% (887) | undefined (0) | 0.0% (838) | 100.0% (49) |
| arrest | M6 | race | BLACK | 15937 | 0.1% (15937) | 60.9% (23) | 0.1% (15126) | 98.3% (811) |
| arrest | M6 | race | BLACK-HISPANIC | 1750 | 0.2% (1750) | 100.0% (3) | 0.0% (1647) | 97.1% (103) |
| arrest | M6 | race | OTHER | 918 | 0.0% (918) | undefined (0) | 0.0% (877) | 100.0% (41) |
| arrest | M6 | race | WHITE | 3233 | 0.1% (3233) | 25.0% (4) | 0.1% (3032) | 99.5% (201) |
| arrest | M6 | race | WHITE-HISPANIC | 7362 | 0.2% (7362) | 53.8% (13) | 0.1% (6956) | 98.3% (406) |
| arrest | M6 | recorded_sex | FEMALE | 2179 | 0.3% (2179) | 50.0% (6) | 0.1% (2015) | 98.2% (164) |
| arrest | M6 | recorded_sex | MALE | 28026 | 0.1% (28026) | 59.5% (37) | 0.1% (26572) | 98.5% (1454) |

## Reading the results

The arrest models seldom predict arrest. This can make prediction rate and FPR gaps look small even when FNR is high. Check the actual group rates and denominators above before interpreting any gap. The 118-record American Indian/Alaskan Native group has especially uncertain estimates.

A status of requires_input is not a numeric fairness score. Some definitions need additional evidence or a nonzero denominator. The saved values files retain the status and reason for each such row. The notebook now displays those rows separately on rerun.

These are descriptive group comparisons of recorded police actions. They do not establish causal discrimination. The joint four-class outcome needs a separate class-specific interpretation. The test split has not been used here.
