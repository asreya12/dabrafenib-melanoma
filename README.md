# Dabrafenib response in melanoma cell lines

Do melanoma cell lines with a BRAF hotspot respond differently to dabrafenib than lines with an NRAS hotspot?

In a selected panel of 45 cell lines, the BRAF group had a **lower median viability AUC** than the NRAS group. Lower area under the cell viability curve (AUC) indicates greater drug sensitivity within this screen.

![Dabrafenib response by cell line. The BRAF group spans a wider range, with a lower median than the NRAS group.](response.png)

| Hotspot group | Cell lines | Median AUC | Observed range |
| --- | ---: | ---: | ---: |
| BRAF | 37 | 0.550 | 0.097–0.979 |
| NRAS | 8 | 0.964 | 0.867–0.990 |

The difference between medians was **0.414 AUC units** (NRAS minus BRAF). The individual responses overlap. Some BRAF lines had higher AUCs than some NRAS lines, so the group median alone cannot predict how a particular line will respond.

## Why the join matters

GDSC calls one line `A375` and DepMap calls it `A-375`. The shared Sanger model ID, `SIDM00795`, links them. Matching names exactly would have dropped five lines, all in the BRAF group.

| Matching rule | Lines retained | BRAF median | NRAS median | Median gap |
| --- | ---: | ---: | ---: | ---: |
| Exact cell line name | 40 | 0.532 | 0.964 | 0.432 |
| Sanger model ID | 45 | 0.550 | 0.964 | 0.414 |

The analysis checks that every model ID appears once in each input, rejects missing or unmatched records and checks that every AUC is between 0 and 1. The name comparison illustrates the effect of losing records.

## Reproduce the analysis

[Read the executed notebook](analysis.ipynb) for the joins, checks, group comparisons and figure. GitHub displays the saved outputs. To run the script locally, download the repository, open a terminal in its folder and run these commands with Python 3.12.

```bash
python -m pip install -r requirements.txt
python analysis.py
```

The script reads [response.csv](response.csv) and [mutations.csv](mutations.csv), then writes [summary.csv](summary.csv) and [response.png](response.png). The notebook uses the same input files. To run it in Google Colab, upload the notebook and use the Files sidebar to upload both CSVs before running the cells.

## Data and selection

The analysis uses two prepared extracts. Each row represents one cell line. [sources.csv](sources.csv) records the original GDSC curve ID, DepMap ID, hotspot calls and source record numbers.

1. Start with 54 cell lines classified as SKCM in GDSC2. Keep the 51 with a DepMap melanoma label of MEL or SKCM.
2. Retain the 48 with a positive hotspot call in one of NRAS or BRAF and a zero call in the other. These are gene-level groups. The labels do not establish a specific mutation such as BRAF V600E.
3. Preserve the same 45 lines measured in all six screens of the parent analysis (1036, 1062, 1372, 1373, 1564 and 1908). Use only dabrafenib, screen 1373, for this comparison. This rule excludes one otherwise eligible line with a dabrafenib measurement.

This is an exploratory comparison of laboratory models. Only eight NRAS lines were available, the complete-panel requirement may affect representativeness, and other biological differences between the groups could influence response. These findings do not establish a causal effect or predict a patient's treatment outcome.

## Sources

- Wellcome Sanger Institute and collaborators. [Genomics of Drug Sensitivity in Cancer, GDSC2 release 8.5, 27 October 2023](https://cog.sanger.ac.uk/cancerrxgene/GDSC_release8.5/GDSC2_fitted_dose_response_27Oct23.xlsx). Fitted response data filtered to one screen and the selected cell lines. See [Iorio et al., Cell (2016)](https://doi.org/10.1016/j.cell.2016.06.017).
- DepMap, Broad (2024). [DepMap 24Q4 Public](https://doi.org/10.25452/figshare.plus.27993248.v1), Figshare+, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Model.csv and OmicsSomaticMutationsMatrixHotspot.csv were joined, filtered and used to derive the hotspot groups.
