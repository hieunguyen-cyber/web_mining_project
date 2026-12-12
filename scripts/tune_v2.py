"""Tune AMP-WM controller coefficients on fixture v2 *dev* tasks only.

Usage: python scripts/tune_v2.py --embedder DIR --nli-model DIR [--grid FILE] [--out FILE]
The selected coefficients are written to configs/fixture-v2-tuned.json (budget limits
unchanged) and must be frozen before any test-split run (docs/PREREGISTRATION.md).
"""

import argparse
import json
import sys
from dataclasses import asdict, replace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ampwm.backends import load_embedder  # noqa: E402
from ampwm.common import read, write  # noqa: E402
from ampwm.data import Snapshot  # noqa: E402
from ampwm.engine import Budget  # noqa: E402
from ampwm.evaluation import tune  # noqa: E402
from ampwm.language import TransformerNLI  # noqa: E402
from ampwm.retrieval import Index  # noqa: E402

V2 = ROOT / "data" / "fixture_v2"


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--embedder")
    p.add_argument("--nli-model")
    p.add_argument("--grid", default=str(ROOT / "configs" / "tuning-grid-v2.json"))
    p.add_argument("--config", default=str(ROOT / "configs" / "fixture-v2.json"))
    p.add_argument("--out", default=str(ROOT / "configs" / "fixture-v2-tuned.json"))
    p.add_argument("--log", default=str(ROOT / "results" / "v2" / "tuning.json"))
    a = p.parse_args(argv)
    embedder = load_embedder(a.embedder) if a.embedder else None
    nli = TransformerNLI(a.nli_model) if a.nli_model else None
    index = Index(Snapshot.load(V2 / "snapshot.json"), embedder)
    tasks = read(V2 / "tasks.dev.json")
    base = Budget(**read(a.config))
    result = tune(tasks, read(V2 / "gold.json"), index, base, read(a.grid), nli)
    result.update(
        embedder=index.embedder.version,
        nli=getattr(nli, "version", "lexical"),
        tasks=len(tasks),
        split="dev",
    )
    write(Path(a.log), result)
    tuned = {k: v for k, v in asdict(replace(base, **result["selected"])).items()}
    write(Path(a.out), tuned)
    print(
        json.dumps({"selected": result["selected"], "ties": result["ties"]}, indent=1)
    )
    for t in sorted(result["trials"], key=lambda t: -t["objective"])[:5]:
        print(round(t["objective"], 4), t["parameters"])


if __name__ == "__main__":
    main()
