"""Smoothed category statistics fitted out of fold and on the final training set."""
from collections import defaultdict

import numpy as np
from sklearn.model_selection import KFold

from src.domain.numeric import number, sample_records


def learn(rows, targets, key, weight):
    counts = defaultdict(int)
    totals = defaultdict(float)
    prior = float(np.mean(targets))
    for row, target in zip(rows, targets):
        category = row[key]
        counts[category] += 1
        totals[category] += target
    encoding = {key: (totals[key] + prior * weight) / (count + weight) for key, count in counts.items()}
    return encoding, prior, dict(counts)


def evaluate(rows, params):
    categories = ("glaze_code", "kiln_zone")
    target = np.array([row["rework"] for row in rows])
    scores = np.empty(len(rows))
    unseen = np.zeros(len(rows), dtype=bool)
    for train, validate in KFold(n_splits=5, shuffle=True, random_state=27).split(rows):
        history = [rows[i] for i in train]
        glaze, prior, _ = learn(history, target[train], categories[0], params.prior_weight)
        zones, _, _ = learn(history, target[train], categories[1], params.prior_weight)
        for idx in validate:
            code, zone = (rows[idx][key] for key in categories)
            unseen[idx] = code not in glaze or zone not in zones
            scores[idx] = 0.75 * glaze.get(code, prior) + 0.25 * zones.get(zone, prior)
    codebook = {}
    for category in categories:
        encoded, prior, counts = learn(rows, target, category, params.prior_weight)
        codebook[category] = {name: {"rate": number(rate), "count": counts[name]} for name, rate in encoded.items()}
    return {
        "metrics": {"unseen_fraction": number(unseen.mean()), "oof_brier": number(np.mean((scores - target) ** 2))},
        "diagnostics": {"production_codebook": codebook, "unknown_category_prior": number(prior), "folds": 5},
        "records": sample_records(rows, scores, unseen, "encoded_rework"),
    }
