# How to check the package

Run these commands from the folder containing `run.py`. Work on a copy. Python 3.12 was used to prepare this draft. The standard library numerical path is designed for Python 3.11+. No credentials, notebook service or network are needed after download.

| What to check | Command | What success means |
|:--|:--|:--|
| Saved inputs → results, explorer | `python run.py` | Density +0.963642, matched early +0.376938 and late +0.276195 |
| Nine regression checks | `python -m unittest discover -s tests -v` | Input integrity, published values, calculations, missingness, deterministic tables, synthetic reference counts |
| Explorer controls, optional Node.js | `node tests/explorer.cjs` | Checks arithmetic in a mock document, not browser layout |
| Original Excel → snapshots | `python tools/extract.py /path/to/extracted/files` | All nine tables match; compare file identity separately |
| Figure and report | `python run.py --publish` | Requires [two direct dependencies](../requirements.txt). Inspect the four pages and figure. |

For the strongest check, **run the tests before overwriting any output**. They rebuild numerical files and the HTML in a temporary directory, compare them with the included versions, and check the primary estimate with an independent implementation. Then run the main script. Minor platform differences in fonts or PDF metadata are not statistical discrepancies. Python versions and platforms may differ in their last floating-point digits. Use a UTF-8 locale; on Windows use `python -X utf8` if necessary.

The [study notebook](../Start.ipynb) independently reads three of the snapshots for the primary steps. It does not import the study code. Its stored outputs were computed with the local data; the hosted upload flow is optional and is not required to reproduce the results. Do not trust a new ZIP or a notebook just because it has the same name: inspect its code first.

[The synthetic particle test](../tests/test_training.py) checks the expected connected components of the pattern in Python. It does not run Fiji, validate ComDet or prove accuracy on cells. [The calibration guide](../fiji/README.md) sets out the manual check.

## Checks that should fail

On a **temporary copy only**, append a space to data/2C.json and run the analysis. The numerical input has not changed, but its file fingerprint has. The loader should stop before writing new results. Restore from an unmodified ZIP. This is why generated artifacts should not be manually patched.

## Reading the outputs

- Study summaries: [summary.json](../results/summary.json), [panel_means.csv](../results/panel_means.csv) and [published_check.csv](../results/published_check.csv).
- Differences: [batches](../results/batches.csv) → [donors](../results/donors.csv) → [weights](../results/weights.csv). Deltas are in particles/µm unless an endpoint has other units.
- Coverage: [time_coverage](../results/time_coverage.csv) → [time](../results/time.csv) → [coverage_steps](../results/coverage_steps.csv).
- Exposure codes are local to a workbook. A blank comparison is not a zero. Every denominator is a count of rows, batches or lines as labelled.
- The optional full release can be checked using the included SHA256SUMS file **before** editing or rebuilding. From the root, use `python tools/verify.py`. The manifest does not cover itself.
