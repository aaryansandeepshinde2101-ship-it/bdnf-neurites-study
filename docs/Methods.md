# Study design and limitations

[Schmidt et al.](https://doi.org/10.7554/eLife.104006) exposed human iPSC-derived cortical neuron cultures to a short psilocin pulse. They measured fluorescent particles positive for brain-derived neurotrophic factor (BDNF) per micrometre of neurite. This exploratory secondary analysis starts with their [worksheet values](https://doi.org/10.5061/dryad.xsj3tx9w3). The [microscopy](../figures/README.md) is illustrative and did not supply any new counts.

## Unit of analysis

Figure 2C contains 613 control and 529 exposed segment measurements. The data identify a donor line and a culture batch, but do not provide a complete mapping to cells, wells or treatment assignment. The 1,142 records therefore cannot be treated as 1,142 independent donors. Matching refers to line and batch labels, not individual neurons. [Experimental units: Lazic et al.](https://doi.org/10.1371/journal.pbio.2005282)

The [published summary comparison](../results/published_check.csv) covers eight combinations of condition and endpoint, including both Figure 2C groups. Each row count, mean and sample standard deviation matches the reported precision. The pooled summaries and the line-weighted contrast answer different questions.

## Difference at 24 hours

For each [line and batch](../results/batches.csv), the control mean was subtracted from the exposed mean. Two control-only batches could not contribute a matched difference. Batch differences were averaged within each [line](../results/donors.csv), and the four line means received equal weight. The estimate describes the four supplied lines, not a random sample of people.

| Averaging unit | Difference from control (particles/µm) |
|:--|--:|
| All segments, including unmatched controls | +1.144 |
| Segments in matched batches | +0.991 |
| Each matched batch equally | +0.937 |
| Each donor line equally | +0.964 |

[Alternative weights](../results/weights.csv) include a within-batch median comparison. Omitting any single donor line gives estimates from +0.829 to +1.039. This [range](../results/influence.csv) is not a confidence interval.

A [model-based 95% interval](../results/donor_uncertainty.csv) of +0.491 to +1.437 assumes independent, normally distributed donor differences. With just four lines, the assumptions are difficult to assess. Under independent, symmetric signs, only 16 sign assignments exist. Two have an absolute mean at least as large as observed ([two-sided reference](../results/sign_reference.csv) = 0.125). Neither calculation reproduces the paper’s significance test or identifies the randomization unit.

## Time and sample composition

All 998 control and 24-hour entries in Figure 2, supplement 1G match Figure 2C numerically by line, batch, condition and density, allowing each occurrence to match at most once. Numerical overlap does not identify individual cells. The panels were analyzed separately, not pooled as independent evidence. [Panel overlap](../results/overlap.csv) · [Match records](../results/anchor_matches.csv)

The [composition analysis](../results/coverage_steps.csv) restricts Figure 2C first to the three lines seen at 48 hours, then to the four batches with all three conditions in the supplement. The 24-hour estimate changes from +0.964 to +0.950 and then to +0.377. Restricting by batch accounts for most of that shift.

The [complete groups](../results/time_coverage.csv) use a single control category in the supplement. Each exposed mean was contrasted with the same control mean in that batch, so the control cancels in the [48-hour minus 24-hour difference](../results/time.csv) of -0.101 particles/µm. These are separate group measurements; individual neurites cannot be tracked over time.

## Supplementary measurements

- **Particle counts and lengths.** The [180 segment records](../results/segment_density.csv) in Figure 2, supplement 1F contain MAP2 and Tau measurements from one line. All [360 densities](../results/recalculated.csv) agreed with count divided by length. The [normalization comparison](../results/compartments.csv) distinguishes an average of ratios from a ratio of totals. These checks concern arithmetic, not detection accuracy.
- **Branching.** Three Figure 4B records have zero total intersections but no observed radii. Missing entries were preserved rather than interpreted as measured zeros. [Flagged rows](../results/sholl_flags.csv) · [Coverage](../results/sholl_coverage.csv) · [Sensitivity](../results/sholl_sensitivity.csv).
- **Synaptic markers.** The Figure 5G-H workbook uses different exposure times. The five ratios per row were recalculated separately. [Marker and branching summaries](../results/other_batches.csv) are not additional BDNF replicates.

The study team acquired the images and measured the samples. The public tables do not establish detection accuracy, functional connectivity, secretion or clinical benefit. AI assisted with the analysis code, visualizations and text.

[Measurement definitions](../data/README.md) · [Statistical implementation](../src/study.py) · [Quality checks](../tests/test_study.py) · [Project overview](../README.md)
