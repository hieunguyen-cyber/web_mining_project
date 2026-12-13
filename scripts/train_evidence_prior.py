"""Fit a page relevance prior using only the fixture development topics."""

import sys
from pathlib import Path

import numpy as np
from sklearn.feature_extraction import DictVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score
from sklearn.model_selection import LeaveOneGroupOut

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ampwm.common import read, write  # noqa: E402
from ampwm.data import Snapshot  # noqa: E402
from ampwm.evidence_prior import features  # noqa: E402
from ampwm.retrieval import Index  # noqa: E402


def fit(rows, labels):
    vectorizer = DictVectorizer()
    matrix = vectorizer.fit_transform(rows)
    keep = np.asarray(matrix.sum(axis=0)).ravel() >= 4
    model = LogisticRegression(C=1.0, max_iter=500).fit(matrix[:, keep], labels)
    return vectorizer, keep, model


def main():
    root = ROOT / "data/fixture_v2"
    tasks = [t for t in read(root / "tasks.dev.json") if t["type"] == "research"]
    if not tasks or any(t["split"] != "dev" for t in tasks):
        raise ValueError("Expected development tasks only")
    gold = read(root / "gold.json")
    allowed = {url for t in tasks for url in gold[t["id"]]["origins"]}
    pages = Snapshot.load(root / "snapshot.json").pages.values()
    index = Index(Snapshot([p for p in pages if p.canonical in allowed]))
    rows, labels, groups = [], [], []
    for task in tasks:
        record = gold[task["id"]]
        positive = {e["url"] for e in record["evidence"]}
        for hit in index.search(task["question"], len(index.pages)):
            if hit.page.canonical in record["origins"]:
                rows.append(features(hit))
                labels.append(int(hit.page.canonical in positive))
                groups.append(task["id"])
    y = np.array(labels)
    predictions = np.zeros(len(rows))
    for train, valid in LeaveOneGroupOut().split(rows, y, groups):
        vec, keep, model = fit([rows[i] for i in train], y[train])
        matrix = vec.transform([rows[i] for i in valid])[:, keep]
        predictions[valid] = model.predict_proba(matrix)[:, 1]
    vec, keep, model = fit(rows, y)
    weights = dict(zip(vec.get_feature_names_out()[keep], model.coef_[0].tolist()))
    stats = dict(topics=len(set(groups)), pages=len(rows), positives=sum(labels),
                 features=len(weights), grouped_ap=float(average_precision_score(y, predictions)))
    write(ROOT / "configs/fixture-prior.json", {
        "schema": "snippet-logit-v1", "bias": float(model.intercept_[0]),
        "weights": weights, "dev": stats,
    })
    print(stats)


if __name__ == "__main__":
    main()
