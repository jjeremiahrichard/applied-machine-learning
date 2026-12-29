# Applied machine learning

[View these projects on my portfolio →](https://jjeremiahrichard.github.io/-Engineering-Portfolio/projects/applied-machine-learning/)

I used three undergraduate projects at Hardin-Simmons University to explore how the question changes the way I measure success. A passenger prediction has a correct answer. Solar output has a measurable error. A group of campsites has no single correct label.

|Project|Method|Saved result|Code|
|---|---|---|---|
|[Spaceship Titanic](spaceship-titanic/README.md)|Classification with XGBoost|80.79% validation accuracy|[Notebook](spaceship-titanic/analysis.ipynb)|
|[Solar power](solar-power/README.md)|Random forest regression|0.9863 test R²|[Notebook](solar-power/analysis.ipynb)|
|[Campsites](campsites/README.md)|K-means clustering|129,744 records in three clusters|[Notebook](campsites/analysis.ipynb)|

## What I learned

The solar model had the highest-looking score, but a random split answers a narrower question than an off-grid power planner would ask. I would hold out future dates before using it to plan storage. In the campsite project, the sampled silhouette score of 0.3611 made it especially important to check how groups differed in practice.

## Run a notebook

Open a project folder for the dataset and instructions. Import its notebook into Kaggle, attach the listed inputs and run it in a fresh Python session. For local Jupyter use, install the packages in requirements.txt and adjust the input paths. The saved exports did not specify exact package versions.

The results come from the original runs. These copies keep the analysis code with new section headings and omit saved cell outputs, datasets and generated submissions.

## Citations

Refer to [citations.txt](citations.txt).
