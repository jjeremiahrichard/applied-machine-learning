# Spaceship Titanic

[Notebook](analysis.ipynb) · [Environment setup](../README.md#run-the-notebooks) · [Portfolio](https://jjeremiahrichard.github.io/-Engineering-Portfolio/projects/applied-machine-learning/)

**Can a passenger’s travel details and spending predict whether they were transported?** I compared three classifiers using the same held-out passengers. XGBoost improved on the logistic baseline by 1.89 percentage points.

|Model|Original Kaggle validation accuracy|
|---|---:|
|XGBoost|80.79%|
|Logistic regression|78.90%|
|Random forest|76.77%|

These are saved validation scores. The full competition dataset was unavailable during the reproduction check. The synthetic test below verifies the workflow only.

## Run with competition data

1. Complete the [environment setup](../README.md#run-the-notebooks).
2. Sign in to [Kaggle’s Spaceship Titanic competition](https://www.kaggle.com/competitions/spaceship-titanic/data), complete its access requirements and download the competition ZIP. Check that `train.csv` and `test.csv` are at the root of the archive.
3. From the repository root, run the following command. Replace the path if you saved the ZIP elsewhere.

```bash
python run.py spaceship-titanic --zip "$HOME/Downloads/spaceship-titanic.zip"
```

If you already extracted the files, put both CSVs in `data/spaceship-titanic/` and run `python run.py spaceship-titanic`. Keep the original CSV headers. The competition labels belong only in the training file.

The run produces `outputs/spaceship-titanic/executed.ipynb` and `outputs/spaceship-titanic/submission.csv`. Check that the submission has one row per test passenger, in the original order, with columns `PassengerId` and `Transported`. It is never sent to Kaggle automatically.

## Test without Kaggle access

```bash
python tests/check_spaceship.py
```

The test creates a temporary competition-style ZIP with 120 synthetic training passengers and 20 test passengers. It includes missing values and a previously unseen category. It runs all three model fits, checks output IDs and Boolean predictions, then discards the temporary files.

## Why the comparison matters

I extracted cabin location and travel-group features, combined five types of spending and treated missing purchases during cryosleep as zero. I used a stratified 80/20 split with seed 42. The preprocessing pipelines fit imputation and encoding within each training fold.

The logistic and random forest searches use five folds. XGBoost uses a fixed configuration. The notebook selects the highest validation score and refits that model on all labeled records. The 120 forest fits in the search can take several minutes on the full dataset.

Passengers traveling together can appear on both sides of the split, and group sizes were computed before splitting. To estimate accuracy for unfamiliar travel parties, I would split by group and compute features independently for each partition.

## Citations

Refer to [citations.txt](../citations.txt).
