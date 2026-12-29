"""Exercise the complete passenger notebook without competition credentials."""
import csv
from pathlib import Path
import random
import shutil
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def write_table(path, count, start, train):
    rng = random.Random(start)
    fields = ("PassengerId HomePlanet CryoSleep Cabin Destination Age VIP RoomService "
              "FoodCourt ShoppingMall Spa VRDeck Name").split()
    if train:
        fields.append("Transported")
    with path.open("w", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(fields)
        for i in range(count):
            group = start + i // 2
            planet = rng.choice(["Earth", "Mars", "Europa", ""])
            if not train and i == 0:
                planet = "New category"
            row = [f"{group:04}_{i % 2 + 1:02}", planet, rng.choice([True, False, ""]),
                   f"B/{i}/P" if i % 7 else "", "Destination", i % 80 if i % 9 else "",
                   rng.choice([True, False, ""])]
            row += [rng.choice([0, "", 25, 75]) for _ in range(5)] + ["Example"]
            if train:
                row.append(i % 3 == 0)
            writer.writerow(row)


with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    project = "spaceship-titanic"
    (root / project).mkdir()
    shutil.copy(ROOT / "run.py", root)
    shutil.copy(ROOT / project / "analysis.ipynb", root / project)
    archive = root / "example.zip"
    with zipfile.ZipFile(archive, "w") as z:
        for name, count, start in [("train.csv", 120, 10), ("test.csv", 20, 1000)]:
            write_table(root / name, count, start, name == "train.csv")
            z.write(root / name, name)
    run = subprocess.run([sys.executable, "run.py", project, "--zip", str(archive)],
                         cwd=root, capture_output=True, text=True)
    if run.returncode:
        sys.exit(run.stdout + run.stderr)
    with (root / "outputs" / project / "submission.csv").open() as f:
        results = list(csv.DictReader(f))
    with (root / "test.csv").open() as f:
        ids = [row["PassengerId"] for row in csv.DictReader(f)]
    assert [r["PassengerId"] for r in results] == ids
    assert all(r["Transported"] in {"True", "False"} for r in results)
    print("Synthetic test passed: 120 training rows, 20 predictions in order.")
