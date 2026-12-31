# Methods, assumptions and decisions

**Design:** exploratory secondary analysis of quantitative tables from one published study. The analytic choices below were developed while inspecting the data. This is not a preregistration, an independent experimental replication or a novelty claim.

## 1. What was measured?

Schmidt et al. studied human iPSC-derived cortical neuron cultures. In [their microscopy methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC13030890/), the investigators describe multiple regions of interest per image. They counted fluorescent spots using ComDet in ImageJ and normalized by the neurite length spanned within the region. The primary endpoint is BDNF-positive particles/µm. A density may increase because counts change, lengths change, or both. Neither secretion nor synaptic function is observed by this endpoint.

The numerical reanalysis starts **after** particle detection. The table lacks a reliable key from each segment to a neuron, field, well or independent assignment unit. Donor line is the highest grouping level used here; the public line and batch IDs are not sufficient to reconstruct the randomization scheme. We assume batch codes identify comparable groups only within a line and panel. A shared batch number alone is insufficient for matching. Labels are used as documented, not as evidence that the same segment was imaged twice.

## 2. Reproduce before extending

Compare observed segment counts, means and sample standard deviations with the paper's group statistics, rounded to the reported precision. See [published_check.csv](../results/published_check.csv). The Figure 2C rows give control 613 and exposed 529. The observed values at 25 and 50 µm in Figure 4B yield six further checks. These verify selected summaries, not the original inferential tests, segmentation choices or all figures.

## 3. Decide who gets equal weight

Primary descriptive target: among the four observed lines, what is the average within-batch difference at 24 h when each line contributes equally?

1. Group by combined line and batch. Average the density separately in each condition.
2. Require a control and 24 h mean. Subtract control from exposed within the same group. No pairing of individual segments is assumed. Line 13 batch 4 and line 14 batch 2 contain 45 controls each but no exposed rows; show them in [batches.csv](../results/batches.csv) and omit them from matched contrasts. No imputation.
3. Average the available batch differences within each line, then average the four line results. Lines 11, 13, 14, 16 supply 5, 3, 1, 2 matched batches. The 11 groups contain 523 control and 529 exposed segments. A line with five batches need not represent five donors.

A segment-weighted analysis, all rows included, estimates a difference of +1.144. Restricting it to eligible groups gives +0.991. Equal weight per batch gives +0.937; the main equal-line analysis gives +0.964. Replacing the within-condition means with medians while preserving the hierarchy gives +0.868. These quantities refer to different units. Choosing among them after seeing which is largest would be poor practice. [Weights](../results/weights.csv) · [Donor estimates](../results/donors.csv).

## 4. How much evidence do four lines provide?

The main outputs are effect sizes, individual batch results, [leave-one-out checks](../results/influence.csv) and the full denominator counts. Omitting line 13 yields the smallest estimate (+0.829). Omitting a batch that was the only match for a donor also removes that donor. The influence range is not a confidence interval.

Two calculations make the small sample size explicit. Neither is the authors’ significance test:

- [Model-based interval](../results/donor_uncertainty.csv). If four donor differences were independent draws from the same normal distribution, the conventional 95% interval would use the mean ± 3.182446 × sample SD / √4 (three degrees of freedom). This gives +0.491 to +1.437 particles/µm. Independence, representativeness and normality cannot be established here. Each line is itself estimated from a different number of batches.
- [Sign reference](../results/sign_reference.csv). Hold the magnitudes of the four donor differences fixed and enumerate every positive/negative sign pattern. With independent fair signs under a symmetry null, 2 of 16 patterns have an absolute mean at least as large as observed (0.125). This is the finest attainable two-sided tail here. The signs are a mathematical reference, not 16 new experiments or a design-based randomization test. Compare this resolution with the model interval before interpreting uncertainty.

No tests across all markers or mechanistic arms, multiple-testing claims or clinical generalizations. An independent analysis would need the treatment allocation map and sample identifiers. See [Lazic et al. (2018)](https://doi.org/10.1371/journal.pbio.2005282) on experimental units.

## 5. Check for overlap between panels

For six density panels, count occurrences of the exact numerical tuple (line, batch, condition code, density) without rounding. Each pair contributes the smaller multiplicity for each tuple. This prevents repeated zeros or tied values from creating excess matches. A code comparison without validated meaning is only a numerical audit. The shared control and early conditions are the focus. [All pairs](../results/overlap.csv) · [By group](../results/overlap_by_group.csv) · [Source row audit](../results/anchor_matches.csv).

In S2G, all 520 control and 478 early records can be matched to Figure 2C. The early arm also appears in other figures. This is consistent with reuse of reference data for multiple questions. It cannot prove identity of cells or misconduct. Do **not** concatenate figure tables as extra biological replicates. Do not remove repeated values within a panel solely because they are equal.

## 6. Compare the available time groups

Use S2G for the common-batch comparison. Require control, 24 h and 48 h in **each** line–batch group. The complete keys are 11/1, 13/1, 16/1 and 16/2. One control code is supplied. Within each complete group subtract the same control mean from each exposed mean, so subtracting the two differences cancels the control. Average across batches within line, then over three lines. The 48 h group has 170 rows.

[Coverage steps](../results/coverage_steps.csv) first restrict 2C to the three lines represented at 48 h, then use only complete S2G groups at 24 h, then switch the time. The changes are −0.014, −0.573 and −0.101 particles/µm. The breakdown depends on the order of restrictions. The last step is a group contrast. Each of the four later batch means lies below its own early mean and above the supplied control mean. This does not identify the same neurites across time or establish the duration of a response. The inclusion mechanism for later batches is unknown. [Coverage](../results/time_coverage.csv) · [Group estimates](../results/time.csv).

## 7. Audit the measurement, then examine secondary endpoints

**Figure 2 supplement 1F.** For 180 records in two batches of line 14, check length > 0 and integer counts for both MAP2 and Tau. Compare computed count/length with each supplied value. Contrast the mean density of the individual segments with total particles divided by total length for each arm. The latter weights long segments more. The pooled changes range from +0.608 to +0.632 for MAP2 and +0.652 to +0.666 for Tau depending on normalization. These are within one line. No compartment-by-condition interaction is inferred. [Table](../results/compartments.csv).

**Figure 4B.** Count the observed intersections per radius separately. Do not impute absent values. The stored totals equal the sum of observed intersections and the calculated lengths equal 25 µm × those totals. Three rows have no observed radius but a recorded total of zero. Their missingness mechanism is unknown. Compare original totals against those among rows with at least one measured radius. Partial rows still have incomplete coverage. Calculated length is not an independent outcome. [Flags](../results/sholl_flags.csv) · [Denominators](../results/sholl_coverage.csv) · [Sensitivity](../results/sholl_sensitivity.csv).

**Figure 5G-H workbook.** Rebuild five ratios per row (two intensity per area and three count per length) and summarize each marker separately. The source worksheet uses short PSD labels; article terms are used in the analysis. The workbook contains a separate exposure schedule with day 4 and day 10 groups and a control. Density of PSD-95 is higher in four of four compared batches on day 4 and two of four on day 10. Do not join these rows to the BDNF or branching observations. [Branching and marker batches](../results/other_batches.csv).

These are descriptive checks. Do not promote a marker change into evidence of functional connectivity or use separate endpoints as additional donors.

## 8. What would count as image-level validation?

Request original calibrated multichannel stacks, channel map, ROI masks or coordinates, line→batch→well→image→segment identifiers, the control-time map, threshold logs, acquisition and exclusion metadata, and redistribution permission. Confirm which unit was independently assigned. If obtained, identify a pilot set before any biological comparisons; keep another set for evaluation. Blind condition labels, check scale and saturation, document rejected regions, compare a manual reference against particle detections, and evaluate count and length errors separately. Repeat a fixed sensitivity analysis across threshold choices. Do not infer calibration or randomization from a cropped figure.

The self-contained [Fiji exercise](../fiji/README.md) is only a practice control. These next steps require appropriate data access; no raw image results or original discovery are claimed.
