"""Citation coverage reference demo.

Plain Python, no external packages, no network calls.
Every claim and source below is invented for illustration.
This holds no real document and describes no real answer.
"""

KNOWN_SOURCES = {"doc a", "doc b", "doc c"}

SAMPLE_CLAIMS = [
    {"id": "claim 1", "text": "Revenue grew in the latest period", "citations": ["doc a"]},
    {"id": "claim 2", "text": "The team expanded into a new region", "citations": ["doc b"]},
    {"id": "claim 3", "text": "Margins held steady across both periods", "citations": ["doc a", "doc c"]},
    {"id": "claim 4", "text": "The market will double next year", "citations": []},
    {"id": "claim 5", "text": "Customers renewed at a record rate", "citations": []},
    {"id": "claim 2", "text": "The team expanded into a new region", "citations": ["doc b"]},
    {"id": "", "text": "A claim with no identifier", "citations": ["doc a"]},
    {"id": "claim 6", "text": "", "citations": ["doc a"]},
    {"id": "claim 7", "text": "A claim citing an unknown source", "citations": ["doc x"]},
    {"id": "claim 8", "text": "Costs fell after the process change", "citations": ["doc c"]},
]


def check_coverage(claims):
    accepted = []
    rejections = []
    seen_ids = set()
    covered = []
    uncovered = []

    for item in claims:
        item_id = item.get("id", "")
        if not item_id:
            rejections.append("missing identifier")
            continue
        if item_id in seen_ids:
            rejections.append("duplicate item")
            continue
        text = item.get("text", "")
        if not text:
            rejections.append("missing text")
            continue
        citations = item.get("citations", [])
        if any(source not in KNOWN_SOURCES for source in citations):
            rejections.append("unknown source")
            continue
        seen_ids.add(item_id)
        accepted.append(item)
        if citations:
            covered.append(item_id)
        else:
            uncovered.append(item_id)

    return {
        "received": len(claims),
        "accepted": len(accepted),
        "rejections": sorted(rejections),
        "covered": sorted(covered),
        "uncovered": sorted(uncovered),
    }


def main():
    result = check_coverage(SAMPLE_CLAIMS)

    print("Citation coverage reference demo")
    print("All sample claims and sources are invented.")
    print(f"Claims received: {result['received']}")
    print(f"Claims accepted: {result['accepted']}")
    print(f"Rejection reasons: {', '.join(result['rejections'])}")
    print(f"Covered claims: {', '.join(result['covered'])}")
    print(f"Uncovered claims: {', '.join(result['uncovered'])}")

    assert result["received"] == 10
    assert result["accepted"] == 6
    assert result["rejections"] == [
        "duplicate item",
        "missing identifier",
        "missing text",
        "unknown source",
    ]
    assert result["covered"] == ["claim 1", "claim 2", "claim 3", "claim 8"]
    assert result["uncovered"] == ["claim 4", "claim 5"]

    print("All checks passed.")


if __name__ == "__main__":
    main()
