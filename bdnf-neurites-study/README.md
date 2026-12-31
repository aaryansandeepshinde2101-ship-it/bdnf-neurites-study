# BDNF particle density in human cortical neurons

**Does the 24-hour difference after psilocin exposure hold across donor lines? What can the same batches tell us at 48 hours?**

In these cultures, BDNF-positive particle density was higher on average in all four lines at 24 h. **The apparent change over time depends strongly on which batches are compared.** The later dataset covers four of the eleven batches with matched conditions. Those four already had smaller differences at 24 h.

[Read the four-page report](BDNF-study.pdf) · [Work through six calculations](Start.ipynb) · [Inspect the batch table](results/batches.csv) · [Methods and limitations](docs/Methods.md)

![Each circle represents a difference between batch means. Diamonds are donor averages. The right panel compares the full and restricted groups before changing the time point.](figures/contrasts.png)

## What the numbers mean

The original researchers counted fluorescent particles positive for brain-derived neurotrophic factor (BDNF) along neurites, the projections from neurons. They divided each particle count by the segment length in micrometres. These are published measurements from human iPSC-derived cortical neurons **in culture**. They do not measure a clinical response or the amount of BDNF secreted.

| Which data are compared? | Donor lines | Batches with all required conditions | Difference vs control, particles/µm |
|:--|--:|--:|--:|
| 24 h, Figure 2C | 4 | 11 | +0.964 |
| 24 h, donors represented at 48 h | 3 | 10 | +0.950 |
| 24 h, batches also available at 48 h | 3 | 4 | +0.377 |
| 48 h, those same batches | 3 | 4 | +0.276 |

For each batch, subtract the control mean from the exposed mean. Average these differences within each donor, then average the donor values. The last two rows differ by **−0.101 particles/µm**. This is a comparison of groups, not a record of individual neurons over time. Only one control category is supplied for the time analysis.

## Three checks that matter

- **Reproduction.** The pooled means, sample SDs and row counts agree with the rounded Figure 2C summaries. Six additional summaries agree at two branching radii. [Check all eight](results/published_check.csv).
- **What counts as a replicate?** There are 1,142 Figure 2C rows, but only four lines. The 11 matched batches include one slightly negative difference. Two batches have controls only. Leaving out any one line gives +0.829 to +1.039. [Change the weights](results/weights.csv) or [inspect the omissions](results/influence.csv).
- **Possible reuse.** All 998 control and 24 h entries in the time supplement have exact numerical matches in Figure 2C after accounting for multiplicity. They cannot be treated as independent confirmation. [Audit the overlap](results/overlap.csv).

## Start with one observation

In [source row 2](results/roi_walkthrough.csv) of the compartment table, nine particles along 8.114 µm give **1.109 particles/µm**. The source supplies 360 such densities. All 360 can be rebuilt from counts and lengths. [See every check](results/recalculated.csv) or try the [Fiji calibration exercise](fiji/README.md).

**No software installation:** download [explore.html](explore.html) and open it locally in a browser. It works offline. Switch from *24 h vs control · all available* to *24 h vs control · common groups*. Then switch to *48 h vs control · common groups*. Which switch changes the estimate most? A GitHub file preview will not run JavaScript.

## Rebuild the study

Unzip the project. In a terminal in the folder containing this README, use Python 3.11 or newer. On Windows you may use `py` instead of `python`.

```bash
python run.py
python -m unittest discover -s tests -v
```

This rebuilds the numerical results and offline explorer from the included measurement tables. No internet, Excel, Python packages or original spreadsheets are required for these two commands. To also regenerate the figure and PDF, use a virtual environment and install the two direct plotting dependencies:

```bash
python -m pip install -r requirements.txt
python run.py --publish
```

- [Inputs and provenance](data/README.md) · [Optional workbook verification](tools/extract.py) · [Test details](docs/Verification.md)
- [Numerical analysis](src/study.py) · [Figure](src/charts.py) · [Report generator](src/report.py) · [Explorer logic](src/template.html)
- [Guided exercises](Start.ipynb) · [Review checklist](docs/Next.md) · [Change log](CHANGELOG.md)

## Credit and scope

Schmidt et al. (2026), [*Psilocin fosters neuroplasticity in iPSC-derived human cortical neurons*](https://doi.org/10.7554/eLife.104006), eLife. [Numerical source data, Dryad](https://doi.org/10.5061/dryad.xsj3tx9w3). See [the original microscopy methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC13030890/) and [Lazic et al. on experimental units](https://doi.org/10.1371/journal.pbio.2005282).

This is an exploratory, AI-assisted reanalysis of the authors’ data. It uses no artificial observations in the biological estimates. The Fiji teaching control is separate. No new specimens, raw-image segmentation, independent experimental replication, or peer review of this analysis are claimed.
