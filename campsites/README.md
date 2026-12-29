# What separates campsite groups?

[Notebook](analysis.ipynb) · [Environment setup](../README.md#run-the-notebooks) · [Portfolio](https://jjeremiahrichard.github.io/-Engineering-Portfolio/projects/applied-machine-learning/)

I used K-means to explore whether campsites grouped by geography or how people use them. The smallest group had a clear description. **All 3,237 records were non-electric RV sites.** Another group exposed a data quality problem that a map alone could hide.

## Run this analysis

From the repository root after setup, run

```bash
python run.py campsites
```

This downloads [Recreational Park and Camp Data](https://www.kaggle.com/datasets/jjeremiahrichard/recreational-parkcamp-data) and extracts the root-level `Campsites_API_v1.csv`. A nested duplicate in the ZIP is ignored. To use a downloaded archive, add `--zip /path/to/archive.zip`. Open `outputs/campsites/executed.ipynb` to review the plots and counts.

## How I compared sites

I kept latitude, longitude and accessibility, then encoded 39 site types and three usage categories as binary indicators. I standardized the resulting 45 columns so the magnitude of a coordinate alone would not dominate distance.

I fit one through seven clusters with ten initializations per fit and seed 42. I chose three groups for interpretation and checked separation on a 10,000-site sample. The silhouette score of **0.3611** suggests overlapping groups. It is not a classification accuracy.

![K-means inertia across one to seven clusters](inertia.png)

Adding centers reduces within-group distance. The curve helps compare how much each additional center buys. It cannot establish a uniquely correct number of groups.

## Results from the rerun

|Group by size|Sites|Most common type|At coordinates (0, 0)|
|---|---:|---|---:|
|Largest|101,811|Standard non-electric|0|
|Middle|24,696|Standard non-electric|23,045|
|Smallest|3,237|RV non-electric|732|

The sizes and silhouette score match the original export. Labels can change across runs, so compare the sorted sizes.

**Why the middle group needs scrutiny.** About 93% of that group shares the exact coordinates (0, 0). The values may be placeholders. Dropping missing coordinates does not remove numeric zeros. I retained them to reproduce the original experiment. Before making a geographic claim, I would repeat clustering without those pairs and compare assignments.

## Citations

Refer to [citations.txt](../citations.txt).
