# Solar power generation

[Notebook](analysis.ipynb) · [Environment setup](../README.md#run-the-notebooks) · [Portfolio](https://jjeremiahrichard.github.io/-Engineering-Portfolio/projects/applied-machine-learning/)

**How well can I estimate an inverter’s AC output from weather and time of day?** A random forest limited to ten levels gave the lowest error in my comparison. Its predictions were typically close to the observed output, but the random split made this an easier problem than forecasting.

## Run this analysis

After setup, run from the repository root.

```bash
python run.py solar-power
```

The runner downloads [Solar Power Generation Data](https://www.kaggle.com/datasets/anikannal/solar-power-generation-data) and uses only `Plant_1_Generation_Data.csv` and `Plant_1_Weather_Sensor_Data.csv`. To use a downloaded archive, add `--zip /path/to/archive.zip`. Open `outputs/solar-power/executed.ipynb` to see the plots.

## From measurements to a prediction

1. **Align the clocks.** The generation file uses day-first dates, while the weather file starts with the year. I parsed each format separately and required one weather observation per timestamp. Four of 68,778 readings had no match.
2. **Choose six inputs.** I used irradiation, module temperature, ambient temperature, hour, daylight and the module-to-air temperature difference. I excluded DC output, accumulated yields and equipment identifiers.
3. **Compare five fits.** I reserved 20% of rows with seed 42 and fit all models on the other 80%. I estimated the linear model’s scaling parameters on training rows only.

## Results from the rerun

|Model|Test RMSE|Test R²|
|---|---:|---:|
|Random forest, depth 10|45.99|0.9863|
|Gradient boosting|48.36|0.9848|
|Random forest, depth 5|50.58|0.9834|
|Linear regression|54.90|0.9805|
|Random forest, depth 3|60.77|0.9761|

RMSE measures error in the dataset’s AC power units. Lower is better. The depth-10 result matches the original Kaggle run.

![Actual and predicted AC output with the depth-10 forest residual plot](diagnostics.png)

On the right, a negative residual means the model promised more power than the inverter delivered. That is the direction of error I would watch when sizing battery reserves.

## Where the result stops

All 13,755 test rows shared a timestamp with a training observation. I also compared depths on this same test split. To evaluate forecasting, I would select the depth on earlier time windows, then test once on a later period using only information available at prediction time.

## Citations

Refer to [citations.txt](../citations.txt).
