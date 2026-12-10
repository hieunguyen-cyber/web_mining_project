"""Build an explicitly synthetic AMP-WM acceptance fixture."""

from ampwm.common import write
from ampwm.data import Page, Snapshot

CAPTURED = "2026-10-01T12:00:00Z"


def page(slug, title, text, publisher, origins=(), primary=False):
    return Page(
        f"https://{slug}.acceptance.example/report",
        title,
        text,
        CAPTURED,
        publisher,
        "2026-09-15",
        "Acceptance fixture team",
        origins=origins,
        license="Authored fictional acceptance fixture, CC0",
        primary=primary,
    )


def edge(claim, source, stance):
    return {
        "claim": claim,
        "url": source.url,
        "start": 0,
        "end": len(source.text),
        "stance": stance,
    }


def build():
    overview = page(
        "aster-overview",
        "Aster transit program overview rider access outcomes",
        "The Aster transit program improved wheelchair access for riders.",
        "Aster Transit Office",
        primary=True,
    )
    republication = page(
        "aster-republication",
        "Aster transit program overview rider access outcomes bulletin",
        "The Aster transit program improved wheelchair access for riders.",
        "Aster Transit Bulletin",
        origins=(overview.url,),
    )
    economic = page(
        "aster-cost-study",
        "Aster transit program household travel costs affordability",
        "Aster transit reduced household travel costs for riders.",
        "Regional Mobility Lab",
        primary=True,
    )
    environment = page(
        "aster-noise-study",
        "Aster transit roadside noise near schools environmental impact",
        "Aster transit lowered roadside noise near schools.",
        "School Air and Sound Lab",
        primary=True,
    )
    access_followup = page(
        "aster-access-followup",
        "Aster transit program boarding access for wheelchair riders",
        "The Aster transit program improved wheelchair access for riders.",
        "Community Transit Watch",
        origins=(overview.url,),
    )

    support = page(
        "meridian-press-release",
        "Meridian night service peak wait times department report",
        "The Meridian night service reduced peak wait times.",
        "Meridian Transit Office",
        primary=True,
    )
    repost = page(
        "meridian-reprint",
        "Meridian night service peak wait times office bulletin",
        "The Meridian night service reduced peak wait times.",
        "Meridian Daily Bulletin",
        origins=(support.url,),
    )
    repost_two = page(
        "meridian-reprint-two",
        "Meridian night service peak wait times office update",
        "The Meridian night service reduced peak wait times.",
        "Meridian Transit Bulletin",
        origins=(support.url,),
    )
    repost_three = page(
        "meridian-reprint-three",
        "Meridian night service peak wait times rider update",
        "The Meridian night service reduced peak wait times.",
        "Meridian Rider Bulletin",
        origins=(support.url,),
    )
    refutation = page(
        "meridian-audit",
        "Meridian night service peak wait times primary study original data method independent audit",
        "The Meridian night service did not reduce peak wait times.",
        "Independent Mobility Auditor",
        primary=True,
    )

    task_perspectives = {
        "id": "acceptance-perspectives",
        "split": "test",
        "type": "research",
        "question": "What effects did the Aster transit program have for riders?",
        "perspectives": {
            "access": "wheelchair access and riders",
            "economic": "household travel costs and affordability",
            "environmental": "roadside noise and schools",
        },
    }
    task_grounding = {
        "id": "acceptance-grounding",
        "split": "test",
        "type": "verification",
        "question": "What did the Meridian night service peak wait times office report show?",
        "claims": ["The Meridian night service reduced peak wait times."],
        "perspectives": {
            "temporal": "peak wait times",
        },
    }
    perspective_pages = [
        overview,
        republication,
        economic,
        environment,
        access_followup,
    ]
    grounding_pages = [support, repost, repost_two, repost_three, refutation]
    pages = [*perspective_pages, *grounding_pages]
    Snapshot(pages).save("data/acceptance.snapshot.json")
    write("data/acceptance.tasks.json", [task_perspectives, task_grounding])

    perspective_edges = [
        edge(overview.text, overview, "supports"),
        edge(republication.text, republication, "supports"),
        edge(economic.text, economic, "supports"),
        edge(environment.text, environment, "supports"),
        edge(access_followup.text, access_followup, "supports"),
    ]
    grounding_claim = task_grounding["claims"][0]
    grounding_edges = [
        edge(grounding_claim, support, "supports"),
        edge(grounding_claim, repost, "supports"),
        edge(grounding_claim, repost_two, "supports"),
        edge(grounding_claim, repost_three, "supports"),
        edge(grounding_claim, refutation, "refutes"),
    ]
    write(
        "data/acceptance.gold.json",
        {
            task_perspectives["id"]: {
                "edges": perspective_edges,
                "origins": {
                    overview.url: "study-aster",
                    republication.url: "study-aster",
                    economic.url: "cost-study",
                    environment.url: "noise-study",
                    access_followup.url: "study-aster",
                },
                "perspectives": {
                    "access": [perspective_edges[0], perspective_edges[4]],
                    "economic": [perspective_edges[2]],
                    "environmental": [perspective_edges[3]],
                },
            },
            task_grounding["id"]: {
                "edges": grounding_edges,
                "origins": {
                    support.url: "office-release",
                    repost.url: "office-release",
                    repost_two.url: "office-release",
                    repost_three.url: "office-release",
                    refutation.url: "independent-audit",
                },
                "perspectives": {
                    "temporal": [grounding_edges[0], grounding_edges[2]],
                },
            },
        },
    )


if __name__ == "__main__":
    build()
