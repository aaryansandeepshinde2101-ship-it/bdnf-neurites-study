# Start with one calculation

Open [explore.html](../explore.html) locally in a browser and select **Omit one donor → Line 13**. Check the displayed number with this calculation:

1. Open [donors.csv](../results/donors.csv) and find the difference for lines 11, 14 and 16.
2. Add those three numbers and divide by three. Use all the decimals in the file before rounding.
3. Compare the result to [influence.csv](../results/influence.csv). You should see **+0.829** particles/µm. Why did it decrease when you removed line 13?

**Write your own explanation before sharing the project.** Line 13 had the largest average difference. The other three line averages are positive. This checks whether one line alone explains the direction; it does not test thousands of independent participants.

## Next review session

- Change the explorer to 24 h versus control in common groups, then the corresponding 48 h comparison. Record the number of matched batches as well as the value.
- Edit one calculation in [Start.ipynb](../Start.ipynb), rerun it and check against the CSV. Record the result, your reasoning and a limitation. Do not edit the source data to change the finding.
- If you have Fiji, use the [practice field](../fiji/README.md) and keep a versioned QC log. Never describe its points as real microscopy.
- Add your own review note with the date, what you ran, observed value, any discrepancy, what you changed, and what still needs verification. Only describe work actually performed. The draft was AI-assisted.
- Before public release, review the source, interpretations and credit. Upload the **contents** of the extracted project folder to a repository, keeping the subfolders intact and README.md at the top level. View the chart, links and CSV from the public page. Do not upload the ZIP as the entire repository.

## Ways to extend this work, in order of evidence

| Question | What is available now? | What would change the strength of the answer? |
|:--|:--|:--|
| Does the early difference hold with the same available batches at both times? | Yes, as a descriptive comparison. | Time-specific controls, later coverage of omitted batches, separate validation lines. |
| Is the density sensitive to region length or detection thresholds? | Count/length audit in one line; synthetic exercise only for thresholding. | Raw calibrated stacks, blinded manual annotations and experiment-specific settings. |
| Does one compartment change more than the other? | Only two batches of one line in S2F. | Independently sampled lines with matched compartment-level data and a prespecified interaction test. |

For a new research question, check independent studies and available images before claiming novelty. A well-documented reanalysis is already a useful portfolio contribution.
