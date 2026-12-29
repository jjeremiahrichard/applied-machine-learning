# Spaceship Titanic · passenger classification

XGBoost reached **80.79% validation accuracy**. Logistic regression scored 78.90% and random forest scored 76.77% on the same split.

[Open the notebook](analysis.ipynb) · [Portfolio case study](https://jjeremiahrichard.github.io/-Engineering-Portfolio/projects/applied-machine-learning/)

Could trip details and spending patterns predict whether a passenger was transported? I split cabin codes, derived group size and pooled spending. To handle missing and unseen categories, I put imputation and encoding inside the model pipelines.

## Run on Kaggle

Import the notebook into a fresh Python session and attach the following input.

[Spaceship Titanic competition](https://www.kaggle.com/competitions/spaceship-titanic/data) · train.csv and test.csv

Check the input paths against your mounts, then run all cells in order. The notebook sets aside a stratified 20% validation split with seed 42, compares three models, then refits the selected one and writes submission.csv. The accuracy comes from the local validation set. Members of a travel group can appear on both sides of the split, so a group-based split would be a useful follow-up.

Results above are from the saved export. No data files are included.

## Citations

Refer to [citations.txt](../citations.txt).
