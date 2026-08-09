#!/usr/bin/env python3
"""Maintain a compact local preference store without retaining transcripts."""

from __future__ import annotations

import argparse
import json
import os
import tempfile
from datetime import date
from pathlib import Path


def load_store(path: Path) -> dict:
    if not path.exists():
        return {"version": 1, "preferences": []}
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("version") != 1 or not isinstance(data.get("preferences"), list):
        raise ValueError("Unsupported preference store schema")
    return data


def save_store(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary = tempfile.mkstemp(prefix="preferences-", suffix=".json", dir=path.parent)
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as output:
            json.dump(data, output, ensure_ascii=False, indent=2)
            output.write("\n")
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def normalized(value: str) -> str:
    return " ".join(value.casefold().split())


def record(args: argparse.Namespace) -> None:
    path = Path(args.store).expanduser()
    data = load_store(path)
    today = args.date or date.today().isoformat()
    key = (normalized(args.statement), normalized(args.scope), normalized(args.kind))

    for preference in data["preferences"]:
        existing = (
            normalized(preference["statement"]),
            normalized(preference["scope"]),
            normalized(preference["kind"]),
        )
        if existing == key:
            preference.update(
                evidence=args.evidence,
                confidence=args.confidence,
                status=args.status,
                last_seen=today,
                count=int(preference.get("count", 1)) + 1,
            )
            save_store(path, data)
            print(json.dumps(preference, ensure_ascii=False, indent=2))
            return

    sequence = max(
        (int(item.get("id", "pref-0000").split("-")[-1]) for item in data["preferences"]),
        default=0,
    ) + 1
    preference = {
        "id": f"pref-{sequence:04d}",
        "statement": args.statement.strip(),
        "scope": args.scope,
        "kind": args.kind,
        "evidence": args.evidence,
        "confidence": args.confidence,
        "status": args.status,
        "first_seen": today,
        "last_seen": today,
        "count": 1,
    }
    data["preferences"].append(preference)
    save_store(path, data)
    print(json.dumps(preference, ensure_ascii=False, indent=2))


def list_preferences(args: argparse.Namespace) -> None:
    preferences = load_store(Path(args.store).expanduser())["preferences"]
    if args.scope:
        preferences = [item for item in preferences if item["scope"] == args.scope]
    if args.status:
        preferences = [item for item in preferences if item["status"] == args.status]
    print(json.dumps(preferences, ensure_ascii=False, indent=2))


def parser() -> argparse.ArgumentParser:
    root = argparse.ArgumentParser(description=__doc__)
    commands = root.add_subparsers(dest="command", required=True)

    add = commands.add_parser("record", help="Record or reinforce a compact preference")
    add.add_argument("--store", required=True)
    add.add_argument("--statement", required=True)
    add.add_argument("--scope", required=True)
    add.add_argument(
        "--kind",
        required=True,
        choices=["content", "structure", "depth", "style", "interaction", "automation", "evidence", "environment"],
    )
    add.add_argument("--evidence", required=True, choices=["explicit", "inferred"])
    add.add_argument("--confidence", required=True, choices=["low", "medium", "high"])
    add.add_argument(
        "--status",
        default="observed",
        choices=["observed", "confirmed", "proposed", "applied", "retired"],
    )
    add.add_argument("--date", help="ISO date override for deterministic tests")
    add.set_defaults(function=record)

    show = commands.add_parser("list", help="List preferences")
    show.add_argument("--store", required=True)
    show.add_argument("--scope")
    show.add_argument("--status", choices=["observed", "confirmed", "proposed", "applied", "retired"])
    show.set_defaults(function=list_preferences)
    return root


def main() -> None:
    args = parser().parse_args()
    args.function(args)


if __name__ == "__main__":
    main()
