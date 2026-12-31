# BDNF particle density after psilocin exposure

**How consistent was the 24-hour difference, and which batches also had 48-hour data?**

In human cortical neuron cultures, **all four donor lines** showed higher average density at 24 hours. The difference was **+0.964 BDNF-positive particles per µm** versus control, with each line weighted equally. Only four of the 11 matched batches were also measured at 48 hours. Those four already showed a smaller difference at 24 hours.

[Research brief](BDNF-study.pdf) · [Methods](docs/Methods.md) · [Batch measurements](results/batches.csv) · [Analysis code](src/study.py)

<p align="center">
  <img src="figures/microscopy.png" alt="Published microscopy of control and psilocin-exposed cortical neuron cultures. Tau in grey, BDNF in green and merged channels." width="546">
</p>

*Schmidt et al., [eLife, Figure 2A](https://doi.org/10.7554/eLife.104006), [CC BY](https://creativecommons.org/licenses/by/4.0/). Cropped to panel A. Ctrl: control. Psi: 24 hours after psilocin exposure. Scale bar: 50 µm. The image illustrates the assay; this analysis uses the authors’ numerical measurements.*

## Differences across donor lines

The researchers measured brain-derived neurotrophic factor (BDNF) along neurites, the projections of a neuron. Each circle compares exposed and control samples from the same culture batch. Each diamond shows the average for one donor line.

![Differences at 24 hours in all four donor lines. Circles show batches and diamonds show line means.](figures/donor-lines.png)

**10 of 11 batches** had higher mean density after exposure. The exception was line 11, batch 5 (-0.007 particles/µm). Line 14 contributed only one matched batch, so its two symbols coincide. [Donor estimates](results/donors.csv) · [Weighting comparison](results/weights.csv)

## What changed between 24 and 48 hours?

![The 24-hour difference is smaller when restricted to the four batches also measured at 48 hours.](figures/batch-coverage.png)

Restricting the 24-hour analysis to the four batches measured at both times changed the estimate from **+0.964 to +0.377 particles/µm**. Within those same batches, the 48-hour estimate was **+0.276**. The estimate changed more when the sample was restricted (-0.587) than when the time point changed (-0.101 particles/µm).

These are group averages, not repeated observations of the same neurites. Four donor lines cannot establish a general effect in people. Particle density does not measure BDNF secretion or clinical benefit.

[Batch coverage](results/time_coverage.csv) · [Time comparisons](results/time.csv) · [Offline explorer](explore.html) · [Data sources](data/README.md) · [Analysis tests](tests/test_study.py)

## Sources and contributions

Schmidt et al. collected the measurements and acquired the [microscopy](figures/README.md). [Original study](https://doi.org/10.7554/eLife.104006) · [Dryad data](https://doi.org/10.5061/dryad.xsj3tx9w3).

This secondary analysis used AI assistance for code, figures and writing. It reanalyzes published tables and does not include new experiments or raw-image segmentation.
