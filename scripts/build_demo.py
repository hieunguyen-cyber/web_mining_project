"""Build the authored fictional snapshot and passage-level reference judgements."""

from ampwm.common import write
from ampwm.data import Page, Snapshot

CASES = [
    (
        "transit",
        "Linden night buses",
        "Linden night buses reduced rider waiting times",
        "Linden night buses did not reduce rider waiting times",
        "Linden night buses improved wheelchair access",
        "Linden night buses may have reduced rural coverage",
        {
            "riders": "rider waiting times",
            "accessibility": "wheelchair access",
            "geographic": "rural coverage",
        },
    ),
    (
        "roofs",
        "Marin cool roofs",
        "Marin cool roofs reduced indoor temperatures",
        "Marin cool roofs did not reduce indoor temperatures",
        "Marin cool roofs increased installation costs",
        "Marin cool roofs may have reduced summer cooling demand",
        {
            "thermal": "indoor temperatures",
            "economic": "installation costs",
            "temporal": "summer cooling demand",
        },
    ),
    (
        "refill",
        "Vale refill stations",
        "Vale refill stations reduced plastic waste",
        "Vale refill stations did not reduce plastic waste",
        "Vale refill stations improved household access",
        "Vale refill stations may have increased maintenance costs",
        {
            "environmental": "plastic waste",
            "stakeholder": "household access",
            "economic": "maintenance costs",
        },
    ),
    (
        "library",
        "Arden evening libraries",
        "Arden evening libraries increased student attendance",
        "Arden evening libraries did not increase student attendance",
        "Arden evening libraries improved worker access",
        "Arden evening libraries may have increased winter energy demand",
        {
            "students": "student attendance",
            "stakeholder": "worker access",
            "temporal": "winter energy demand",
        },
    ),
]


def main():
    pages, tasks, gold = [], [], {}
    for i, (key, topic, claim, refutation, secondary, qualified, lenses) in enumerate(
        CASES
    ):
        task = {
            "id": key,
            "split": "dev" if i == 1 else "test",
            "question": f"What effects were reported for {topic}?",
            "type": "research" if key == "refill" else "verification",
            "claims": [claim, secondary, qualified],
            "perspectives": lenses,
        }
        tasks.append(task)
        origin_url = f"https://records.example/{key}/study"
        groups, edges = {}, []
        for host, path, title, sentence, origin, stance, target, publisher in [
            (
                "records",
                "study",
                "trial",
                claim,
                "trial",
                "supports",
                claim,
                "Records Laboratory",
            ),
            (
                "wire",
                "article",
                "dispatch",
                claim,
                "trial",
                "supports",
                claim,
                "Regional Wire",
            ),
            (
                "weekly",
                "brief",
                "reprint",
                claim,
                "trial",
                "supports",
                claim,
                "Weekly Digest",
            ),
            (
                "audit",
                "replication",
                "independent replication",
                refutation,
                "audit",
                "refutes",
                claim,
                "Audit Observatory",
            ),
            (
                "survey",
                "survey",
                "household survey",
                secondary,
                "survey",
                "supports",
                secondary,
                "Survey Cooperative",
            ),
            (
                "field",
                "season",
                "follow up monitoring",
                qualified,
                "field",
                "qualifies",
                qualified,
                "Field Unit",
            ),
        ]:
            url = f"https://{host}.example/{key}/{path}"
            page = Page(
                url,
                topic + " " + title,
                sentence + ".",
                "2026-10-01T12:00:00Z",
                publisher,
                "2026-09-15",
                "Fixture editorial team",
                origins=(origin_url,)
                if host == "wire"
                else (f"https://wire.example/{key}/article",)
                if host == "weekly"
                else (),
                primary=host in {"records", "audit", "survey", "field"},
                license="Original fictional fixture, CC0",
            )
            pages.append(page)
            groups[url] = origin
            edges.append(
                dict(claim=target, url=url, start=0, end=len(page.text), stance=stance)
            )
            if task["type"] == "research" and target != sentence:
                edges.append(
                    dict(
                        claim=sentence,
                        url=url,
                        start=0,
                        end=len(page.text),
                        stance="supports",
                    )
                )
        if task["type"] == "research":
            for e in edges[:3]:
                edges.append(dict(e, claim=refutation, stance="refutes"))
        lens_names = list(lenses)
        gold[key] = {
            "edges": edges,
            "origins": groups,
            "perspectives": {
                lens_names[0]: [e for e in edges if e["claim"] == claim],
                lens_names[1]: [e for e in edges if e["claim"] == secondary],
                lens_names[2]: [e for e in edges if e["claim"] == qualified],
            },
        }
    Snapshot(pages).save("data/demo.snapshot.json")
    write("data/demo.tasks.json", [t for t in tasks if t["split"] == "test"])
    write("data/dev.tasks.json", [t for t in tasks if t["split"] == "dev"])
    write("data/demo.gold.json", gold)


if __name__ == "__main__":
    main()
