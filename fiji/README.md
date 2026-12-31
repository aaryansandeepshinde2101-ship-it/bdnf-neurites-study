# What can I actually measure in Fiji?

**First use a real table, no installation needed.** In [the S2F measurement table](../results/roi_walkthrough.csv), find source row 2. MAP2 labels a neurite segment; its length is 8.114 µm. The authors counted nine BDNF-positive particles. Divide 9 by 8.114 and compare your result with the table. Now try 4 divided by 4.404 for Tau. You should get **1.1092** and **0.9083** particles/µm. The denominator is a length, not a loading-control band. These records are from line 14; do not insert them into Figure 2C.

## A calibration exercise with a known answer

The included [macro](threshold_check.ijm) draws a labelled test field with known numbers of bright squares and speckles. It is a synthetic software control, not a photograph, a simulated treatment or evidence for the paper. It uses ImageJ's connected particle counter, **not** ComDet. No output goes into the study.

1. Use a fresh [Fiji](https://imagej.net/software/fiji/) session. Save any work first. The demo requires an empty Results table and no other open images. Use default uncalibrated spatial settings, not a global scale.
2. Open the .ijm file in the script editor and run it as an ImageJ macro. Look at the Log, then inspect the display. The program replaces the temporary results between passes.
3. Compare with the expected values below. The line is a 200-pixel reference at an assumed 0.10 µm/pixel, or 20 µm. It is drawn **after** detection. The whole artificial field is counted. This is not a biological region of interest (ROI).

| Minimum brightness (8-bit) | Minimum area in pixels | Expected objects | Objects / 20 µm |
|---:|---:|---:|---:|
| 100 | 4 | 9 | 0.45 |
| 160 | 4 | 6 | 0.30 |
| 100 | 1 | 11 | 0.55 |

Six 3×3 squares have intensity 220, three have intensity 130 and two isolated pixels have intensity 220. Raising the threshold loses three dim spots. Relaxing the size filter admits two speckles. A higher count is not inherently better. Record your Fiji version, settings, observed counts, visual check and discrepancies before changing any settings. Expected values are a specification; the macro still needs a local Fiji run.

## Why not measure the paper's screen captures?

The authors report ComDet 0.5.3 in ImageJ, with settings that depend on the experiment. A panel screenshot cannot recover the full regions, channels, acquisition range, calibration or sample selection. Before attempting image-level replication, request the raw stacks and metadata listed in [Methods](../docs/Methods.md). Keep the toy image out of the biological results.

[ImageJ macro reference](https://imagej.net/ij/developer/macro/functions.html) · [Original paper, microscopy methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC13030890/)
