"""Download the pinned checkpoints in configs/models.json (safetensors weights only).

Usage: python scripts/fetch_models.py --out ../models
Files go to <out>/<owner>__<name>; local directories avoid the symlink privilege that
the Hugging Face cache needs on Windows.
"""

import argparse
import json
from pathlib import Path

PATTERNS = ["*.json", "*.safetensors", "*.txt", "*.model"]


def main():
    from huggingface_hub import snapshot_download

    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--config", type=Path, default=Path("configs/models.json"))
    p.add_argument("--roles", nargs="*", help="Only these roles (default: all)")
    a = p.parse_args()
    spec = json.loads(a.config.read_text(encoding="utf-8"))
    for role, model in spec.items():
        if role.startswith("_") or (a.roles and role not in a.roles):
            continue
        target = a.out / model["repo"].replace("/", "__")
        snapshot_download(
            model["repo"],
            revision=model["revision"],
            allow_patterns=PATTERNS,
            local_dir=target,
        )
        print(f"{role}: {model['repo']}@{model['revision'][:12]} -> {target}")


if __name__ == "__main__":
    main()
