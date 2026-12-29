# Applied machine learning

[Engineering portfolio](https://jjeremiahrichard.github.io/-Engineering-Portfolio/projects/applied-machine-learning/) · [Run the notebooks](#run-the-notebooks) · [Reproduction checks](#reproduction-checks)

I used three datasets to answer different kinds of questions. For solar generation, I could measure how far off a prediction was. For passenger classification, I could count correct decisions. For campsites, I had to decide whether the groups I found made sense.

|Start with a question|Result|Verification|
|---|---|---|
|[How closely does weather explain solar output?](solar-power/README.md)|Random forest · test R² **0.9863**|Reproduced on 68,774 matched readings|
|[What separates one group of campsites from another?](campsites/README.md)|K-means · **129,744 sites**, 3 groups|Reproduced sizes and sampled silhouette **0.3611**|
|[Which passengers were transported?](spaceship-titanic/README.md)|XGBoost · **80.79%** validation accuracy|Original Kaggle result. Workflow tested on synthetic data only|

**Start with solar power.** All 13,755 test observations had a timestamp that also appeared in training for another reading. That changes what the high score tells me. The model estimated output under familiar conditions, while the question I care about for an off-grid system is how it handles a future cloudy day.

## Run the notebooks

The tested setup is Linux x86-64 with CPython 3.14.4. You need Python 3.14 with venv support and Git access to this repository. From a terminal, clone once and create a fresh environment. If you already have a checkout, start at the environment step in the repository root.

```bash
git clone https://github.com/jjeremiahrichard/applied-machine-learning.git
cd applied-machine-learning
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
```

The install check should finish with `No broken requirements found.` If you use a ROS workspace or other Python tools, start in a clean shell without an inherited `PYTHONPATH`.

### Try all three without a Kaggle account

Copy the block below into the same terminal. The first two commands download public datasets on the first run. The third uses a temporary synthetic competition ZIP. No manual code edits or separate Jupyter server are required.

```bash
python run.py solar-power
python run.py campsites
python tests/check_spaceship.py
```

Each full dataset run checks the input files, starts a fresh Python kernel and executes the notebook from top to bottom. It prints results in the terminal and saves a new copy with plots in `outputs/<project>/executed.ipynb`. Rerunning replaces that generated copy. The source notebook stays clean.

**Spaceship Titanic** requires the official competition ZIP. Follow the [passenger project instructions](spaceship-titanic/README.md) for the download and command. The account-free check above prints `Synthetic test passed: 120 training rows, 20 predictions in order.` Its files are temporary and its scores do not measure competition performance.

## Reproduction checks

|Command|What to check|
|---|---|
|`python run.py solar-power`|68,774 matched rows, depth-10 test R² 0.9863, RMSE 45.994581|
|`python run.py campsites`|45 scaled features and cluster sizes 101,811 / 24,696 / 3,237. Compare sizes regardless of label order.|
|`python tests/check_spaceship.py`|120 synthetic training records and 20 Boolean predictions in the original ID order|

For an interactive view, run `python -m jupyterlab` after setup and open the executed copy to read the plots. To change the analysis, open the corresponding source `analysis.ipynb` after preparing its inputs. Use the environment's Python kernel.

## If a download fails

- **No internet or a blocked Kaggle request** — download the original ZIP from the dataset link in the project folder. Run `python run.py solar-power --zip /path/to/archive.zip` or substitute `campsites`. Replace the example path with your file.
- **File hash mismatch** — the two public workflows check the exact CSV bytes used for the reported reruns. A changed dataset or re-saved CSV can produce different results. Use the original unmodified archive.
- **Existing input files** — the runner reuses verified files under `data/<project>/`. To test another version, use a separate checkout. To prepare files without training, use `python run.py solar-power --prepare-only` or the corresponding project name.

Data, generated notebooks and submissions are excluded from Git. The dependencies are pinned to the tested reproduction environment. The original Kaggle image versions may differ.

## Citations

Refer to [citations.txt](citations.txt).
