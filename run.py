"""Run one notebook from a fresh kernel using the active Python environment."""
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import sys
import tempfile
from urllib.request import Request, urlopen
from zipfile import BadZipFile, ZipFile

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parent
SOURCES = {
    "solar-power": ("anikannal/solar-power-generation-data", {
        "Plant_1_Generation_Data.csv": "882f75f1c295946633617646cc92343ddb6fb821a2546c82f7e5cc737a13624e",
        "Plant_1_Weather_Sensor_Data.csv": "91325041328745c288cb809aebd8b1b59cde54284500902ead1fb393499d6806",
    }),
    "campsites": ("jjeremiahrichard/recreational-parkcamp-data", {
        "Campsites_API_v1.csv": "f033041c9865a4e4d4f6c066331584134709a15ab8e323e9f6656c5a65e504a4",
    }),
    "spaceship-titanic": (None, {"train.csv": None, "test.csv": None}),
}


def check(path, expected):
    if expected and hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f"{path.name} differs from the tested dataset. Check its version.")


def prepare(project, archive=None):
    dataset, files = SOURCES[project]
    dest = ROOT / "data" / project
    dest.mkdir(parents=True, exist_ok=True)
    if not archive and all((dest / f).is_file() for f in files):
        for name, digest in files.items():
            check(dest / name, digest)
        return
    with tempfile.TemporaryDirectory(dir=dest) as work:
        if not archive:
            if not dataset:
                raise ValueError("Download the competition ZIP first. See spaceship-titanic/README.md.")
            archive = Path(work) / "download.zip"
            url = f"https://api.kaggle.com/v1/datasets/download/{dataset}"
            print(f"Downloading {project} from Kaggle ...", flush=True)
            with urlopen(Request(url), timeout=120) as response, archive.open("wb") as out:
                shutil.copyfileobj(response, out)
        # Copy only the named root entries, never arbitrary ZIP paths.
        with ZipFile(archive) as bundle:
            for name, digest in files.items():
                member = bundle.getinfo(name)
                if member.file_size > 50_000_000:
                    raise ValueError(f"Unexpected file size for {name}")
                path = Path(work) / name
                path.write_bytes(bundle.read(member))
                check(path, digest)
                target = dest / name
                if target.exists() and target.read_bytes() != path.read_bytes():
                    raise ValueError(f"Refusing to replace different input {target}")
        for name in files:
            (Path(work) / name).replace(dest / name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", choices=SOURCES)
    parser.add_argument("--zip", type=Path, help="Use a local Kaggle ZIP instead of downloading")
    parser.add_argument("--prepare-only", action="store_true", help="Only prepare the input files")
    args = parser.parse_args()
    try:
        prepare(args.project, args.zip)
    except (OSError, ValueError, KeyError, BadZipFile) as exc:
        parser.error(f"{exc} See {args.project}/README.md for manual input instructions.")
    if args.prepare_only:
        return
    output = ROOT / "outputs" / args.project
    output.mkdir(parents=True, exist_ok=True)
    notebook = nbformat.read(ROOT / args.project / "analysis.ipynb", as_version=4)
    env = os.environ.copy()
    env.update(OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", OMP_NUM_THREADS="1",
               ML_DATA_DIR=str(ROOT / "data" / args.project))
    client = NotebookClient(notebook, kernel_name="python3", timeout=1800)
    print(f"Executing {args.project} with {sys.executable}", flush=True)
    client.execute(cwd=str(output), env=env)
    nbformat.write(notebook, output / "executed.ipynb")
    for cell in notebook.cells:
        for result in cell.get("outputs", []):
            if result.output_type == "stream" and result.name == "stdout":
                print(result.text.strip())
    print("Completed:", output / "executed.ipynb")


if __name__ == "__main__":
    main()
