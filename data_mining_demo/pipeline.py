from __future__ import annotations


def build_demo_features(records: list[dict[str, str]]) -> list[dict[str, str]]:
    """Return a tiny transformed dataset for demo purposes."""
    return [
        {
            "id": row.get("id", ""),
            "label": row.get("label", "").strip().lower(),
        }
        for row in records
    ]
