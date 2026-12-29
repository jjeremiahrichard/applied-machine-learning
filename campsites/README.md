# Campsites · K-means clustering

I grouped **129,744 campsites** into three clusters. The sampled silhouette score was **0.3611** on 10,000 observations.

[Open the notebook](analysis.ipynb) · [Portfolio case study](https://jjeremiahrichard.github.io/-Engineering-Portfolio/projects/applied-machine-learning/)

Do campsite types and usage patterns separate sites geographically? I removed identifiers, encoded categorical features and standardized the 45 numeric inputs so coordinates and binary indicators could contribute to distance calculations.

## Run on Kaggle

Import the notebook into a fresh Python session and attach the following input.

[Recreational park and camp data](https://www.kaggle.com/datasets/jjeremiahrichard/recreational-parkcamp-data) · Campsites_API_v1.csv

Check the input paths against your mounts, then run all cells in order. Inspect inertia for one through seven clusters, then compare the three selected groups by location, accessibility and site type. They contain 101,811, 24,696 and 3,237 records. The silhouette score indicates overlap. Different scales or encodings could change the partition.

Results above are from the saved export. No data files are included.

## Citations

Refer to [citations.txt](../citations.txt).
