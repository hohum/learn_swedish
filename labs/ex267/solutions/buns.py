"""Day 2. Fatima's bun forecast: make data, train a model, save it in the two forms the runtimes need.

Run: python buns.py     Output: models/sklearn/model.joblib and models/onnx/1/model.onnx
"""
import json
from pathlib import Path

import joblib
import numpy as np
from sklearn.ensemble import RandomForestRegressor

HERE = Path(__file__).resolve().parent
COLUMNS = ["weekday", "temperature", "people_in_office"]  # Monday is 0


def make_data(month: str, rows: int = 500, seed: int = 1):
    """Office days in "july" (warm, few people) or "january" (cold, many people), and the buns eaten."""
    rng = np.random.default_rng(seed)
    weekday = rng.integers(0, 5, rows)
    temperature = rng.normal(*{"july": (21, 4), "january": (-2, 4)}[month], rows)
    people = rng.normal(*{"july": (18, 4), "january": (40, 6)}[month], rows).clip(1)
    buns = people * 0.8 + 8 * (weekday == 4) + rng.normal(0, 2, rows)
    return np.column_stack([weekday, temperature, people]).astype(np.float32), buns.clip(0)


def train():
    x, y = make_data("july")
    # >>> Train a RandomForestRegressor (random_state=1) on x and y, and put it in `model`.
    model = RandomForestRegressor(n_estimators=50, random_state=1).fit(x, y)
    # <<<
    return model


def save(model):
    folder = HERE / "models" / "sklearn"
    folder.mkdir(parents=True, exist_ok=True)
    # >>> Save the model with joblib as model.joblib in `folder`. MLServer looks for that file name.
    joblib.dump(model, folder / "model.joblib")
    # <<<
    # MLServer on your laptop reads this file. On the cluster, environment variables do the same job.
    (folder / "model-settings.json").write_text(json.dumps({
        "name": "buns", "implementation": "mlserver_sklearn.SKLearnModel", "parameters": {"uri": "./model.joblib"}}))

    from skl2onnx import to_onnx  # OpenVINO cannot read scikit-learn files, but it can read ONNX
    onnx_folder = HERE / "models" / "onnx" / "1"  # OpenVINO wants a numbered version folder
    onnx_folder.mkdir(parents=True, exist_ok=True)
    onnx = to_onnx(model, np.zeros((1, len(COLUMNS)), np.float32))
    (onnx_folder / "model.onnx").write_bytes(onnx.SerializeToString())


if __name__ == "__main__":
    model = train()
    save(model)
    friday = np.array([[4, 21, 20]], np.float32)
    print(f"Buns for a warm Friday with 20 people: {model.predict(friday)[0]:.0f}")
