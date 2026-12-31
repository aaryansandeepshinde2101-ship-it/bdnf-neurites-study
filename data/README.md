# Data dictionary and source trail

The tables come from Schmidt et al., [Dryad dataset](https://doi.org/10.5061/dryad.xsj3tx9w3), supplied as Excel workbooks. The dataset is dedicated to the public domain under [CC0](https://creativecommons.org/publicdomain/zero/1.0/). [Microscopy attribution](../figures/README.md). [Article](https://doi.org/10.7554/eLife.104006) · [Dataset record and panel-specific readmes](https://datadryad.org/dataset/doi:10.5061/dryad.xsj3tx9w3).

## Frozen inputs

Each JSON is an array of rows. Element 0 is the untouched header. Data start at source row 2 (element 1). Row order is preserved. Strings that encode IDs are converted to integers when grouping, not in the snapshots. The files store worksheet **values**, including saved results of formulas; they are not Excel documents. The original strings `NA` and any missing values remain distinguishable from numeric zeros. 

[manifest.json](manifest.json) gives filenames, worksheet names, dimensions and SHA-256 digests for the supplied workbooks and each snapshot. Source panels are listed by their Excel labels, not as separate cohorts. All tables start with group, line within group, combined line ID, batch and condition code. Combined line 11, 13, 14 or 16 is the grouping label. Group identifiers include both line and batch. The same numbers do not label the same neuron across assays.

| Input | Rows | Endpoint / role | Codes used |
|:--|--:|:--|:--|
| 2C | 1,142 | BDNF-positive particles per µm, primary | 1 control, 3 at 24 h |
| S2G | 1,168 | Same marker, available time groups | 1 shared control, 3 at 24 h, 4 at 48 h |
| S2F | 180 | Lengths, counts and densities for MAP2 and Tau | 1 control, 2 at 24 h |
| 2E, 2G, S2B, S2D | 405, 360, 376, 303 | Audit overlaps in density tables | Only shared 1 and/or 3 interpreted for overlap |
| 4B | 134 | Sholl intersections at five increasing radii plus derived totals | 1 control, 3 at 24 h, 4 at 48 h |
| 5G-H | 540 | Synapsin, PSD-95 and colocalized particles; intensity/area checks | 1 control, 2 day 4, 3 day 10 |

S2F/G mean Figure 2, figure supplement 1F/G. The workbook called 5G-H contains measurements for the paper’s larger marker panel. Code 3 in that workbook refers to day 10. The schedules and assays are different. No inference about the other treatment arms of 2E, 2G, S2B or S2D is required here. The 4,608 rows are records before auditing overlap, not unique neurites, cells or experiments.

## Source verification

[Workbook comparison](../tools/extract.py) uses the saved worksheet values and SHA-256 checksums, with no formula evaluation or changes to the original files.

## Result provenance

`results/anchor_matches.csv`, `results/recalculated.csv`, `results/segment_density.csv` and `results/sholl_flags.csv` provide original worksheet row numbers. Other tables summarize line, batch, code or endpoint. Blank differences mean no valid contrast. Numeric CSV results retain up to 12 significant digits; the pipeline computes with unrounded input. [References](references.json) are linked from the report.
