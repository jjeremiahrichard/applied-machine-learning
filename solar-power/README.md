# Solar power · AC output regression

A random forest with a maximum depth of 10 achieved **0.9863 test R²** and **45.99 RMSE** across a study of 68,774 observations.

[Open the notebook](analysis.ipynb) · [Portfolio case study](https://jjeremiahrichard.github.io/-Engineering-Portfolio/projects/applied-machine-learning/)

How closely can weather and time of day explain AC output? The weather and generation files used different date formats. I parsed the timestamps before joining the two tables, derived daylight and temperature features, and excluded direct power and yield readings from the predictors.

## Run on Kaggle

Import the notebook into a fresh Python session and attach the following input.

[Solar Power Generation Data](https://www.kaggle.com/datasets/anikannal/solar-power-generation-data) · both Plant 1 generation and weather CSVs

Check the input paths against your mounts, then run all cells in order. The notebook compares linear regression, three forest depths and gradient boosting on a random 80/20 split. Inspect the predicted-versus-actual plot and residuals. Comparing depths on this same split can favor the winning model. Readings near the same timestamp may overlap across splits. A future forecasting test should reserve later dates.

Results above are from the saved export. No data files are included.

## Citations

Refer to [citations.txt](../citations.txt).
