"""Generate the deterministic synthetic observation batch."""
import numpy as np


def observation(i, rng):
    code_index = i % 7
    zone = ("south", "north", "center")[i % 3]
    probability = 0.035 + code_index * 0.095 + 0.08 * (zone == "south")
    return {"glaze_code": "TRIAL-X" if i == 83 else f"GL-{code_index + 10}",
            "kiln_zone": zone, "peak_c": rng.normal(1215, 14), "rework": int(rng.random() < probability)}


def sample_rows():
    rng = np.random.default_rng(551)
    rows = []
    for i in range(180):
        measurements = observation(i, rng)
        values = {key: value.item() if isinstance(value, np.generic) else value for key, value in measurements.items()}
        rows.append({"id": f"glaze-e-{i + 1:03d}", **values})
    return rows
