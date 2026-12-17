[← Portfolio](../README.md)

# OpenSeq

**Co-developer** · First place, Biosolutions Hackathon · June 2026

A plot of thousands of cells can make a pattern easy to see. It’s harder to tell which cells made it into the plot, which filters were applied, and whether someone else could reproduce it. My team built OpenSeq to keep those decisions with the results.

[Open the live dashboard](https://openseq.asreya12.chatgpt.site/) · An authorized account is required.

## Inside the dashboard

![OpenSeq sample dashboard showing 2,643 cells, 13,697 genes and nine clusters](../assets/openseq-dashboard.jpg)

In this example, OpenSeq groups **2,643 peripheral blood cells into nine clusters**. The map shows which cells have similar gene expression profiles. The panel on the right shows how many cells received each label. For example, 1,107 cells were labeled as T cells, or 41.9% of the sample.

## Exploring a run in 3D

![OpenSeq’s interactive 3D UMAP explorer with cells colored by cluster and controls for rotation and export](../assets/openseq.png)

*The explorer displays 601 of 4,000 cells in this example. The 3D view helps researchers explore the clusters. The analysis uses the 2D embedding.*

## From a question to a reproducible run

1. **Choose the cells.** Filter the public [CELLxGENE Census](https://chanzuckerberg.github.io/cellxgene-census/) by tissue, disease, or cell type. Preview the cohort before starting a run.
2. **Inspect the analysis.** Follow quality control, normalization, clustering, and cell-type annotation. Check the marker genes for a cluster or compare expression between groups.
3. **Share the evidence.** Export figures, a differential expression table, and the settings needed to repeat the run. AI-assisted summaries draw on the files that the run produced.

## What travels with a result

| File | What a collaborator can check |
| --- | --- |
| `manifest.json` | Which inputs and settings defined the run |
| `pipeline.log` | What happened at each stage |
| `de_table.csv` | Which genes differed between groups |
| `provenance.json` | Where the results came from |

The React and Vite interface connects to a FastAPI backend. A separate Python pipeline uses Scanpy and AnnData for the analysis.

[Next project · MCAT Review Hub →](mcat-review-hub.md)
