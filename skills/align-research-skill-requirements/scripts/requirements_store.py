#!/usr/bin/env python3
"""Atomically maintain compact AutoSkills requirement profiles."""

from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
from pathlib import Path
from typing import Optional


def load(path: Path) -> dict:
    if not path.exists():
        return {"version": 1, "user_defaults": None, "skills": {}}
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("version") != 1 or not isinstance(data.get("skills"), dict):
        raise ValueError("Unsupported requirements store schema")
    return data


def atomic_save(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temporary = tempfile.mkstemp(prefix="requirements-", suffix=".json", dir=path.parent)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as output:
            json.dump(data, output, ensure_ascii=False, indent=2)
            output.write("\n")
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def validate(profile: dict, expected_skill: Optional[str]) -> None:
    required = {"status", "profile_version", "requirements", "confirmed_at"}
    missing = required.difference(profile)
    if missing:
        raise ValueError(f"Missing fields: {', '.join(sorted(missing))}")
    if profile["status"] not in {"draft", "confirmed", "retired"}:
        raise ValueError("status must be draft, confirmed, or retired")
    if not isinstance(profile["profile_version"], int) or profile["profile_version"] < 1:
        raise ValueError("profile_version must be a positive integer")
    if not isinstance(profile["requirements"], dict):
        raise ValueError("requirements must be an object")
    if expected_skill and profile.get("skill") != expected_skill:
        raise ValueError("profile skill does not match --skill")
    forbidden = {"transcript", "credentials", "secrets"}.intersection(profile)
    if forbidden:
        raise ValueError(f"Forbidden fields: {', '.join(sorted(forbidden))}")


def status(args: argparse.Namespace) -> None:
    data = load(Path(args.store).expanduser())
    profile = data["skills"].get(args.skill)
    print(json.dumps({
        "skill": args.skill,
        "exists": profile is not None,
        "status": profile.get("status") if profile else "missing",
        "profile_version": profile.get("profile_version") if profile else None,
    }, ensure_ascii=False, indent=2))


def get_profile(args: argparse.Namespace) -> None:
    data = load(Path(args.store).expanduser())
    profile = data["user_defaults"] if args.user_defaults else data["skills"].get(args.skill)
    if profile is None:
        raise SystemExit("No matching confirmed requirement profile")
    print(json.dumps(profile, ensure_ascii=False, indent=2))


def put_profile(args: argparse.Namespace) -> None:
    store_path = Path(args.store).expanduser()
    if args.stdin:
        profile = json.load(sys.stdin)
    else:
        profile = json.loads(Path(args.input).expanduser().read_text(encoding="utf-8"))
    validate(profile, None if args.user_defaults else args.skill)
    data = load(store_path)
    existing = data["user_defaults"] if args.user_defaults else data["skills"].get(args.skill)
    if existing and profile["profile_version"] <= existing["profile_version"]:
        raise ValueError("profile_version must increase")
    if args.user_defaults:
        data["user_defaults"] = profile
    else:
        data["skills"][args.skill] = profile
    atomic_save(store_path, data)
    print(json.dumps(profile, ensure_ascii=False, indent=2))


def add_selector(parser: argparse.ArgumentParser) -> None:
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--skill")
    group.add_argument("--user-defaults", action="store_true")


def build_parser() -> argparse.ArgumentParser:
    root = argparse.ArgumentParser(description=__doc__)
    commands = root.add_subparsers(dest="command", required=True)
    check = commands.add_parser("status")
    check.add_argument("--store", required=True)
    check.add_argument("--skill", required=True)
    check.set_defaults(function=status)
    show = commands.add_parser("get")
    show.add_argument("--store", required=True)
    add_selector(show)
    show.set_defaults(function=get_profile)
    put = commands.add_parser("put")
    put.add_argument("--store", required=True)
    source = put.add_mutually_exclusive_group(required=True)
    source.add_argument("--input", help="Read a profile from a JSON file")
    source.add_argument("--stdin", action="store_true", help="Read a profile from standard input")
    add_selector(put)
    put.set_defaults(function=put_profile)
    return root


def main() -> None:
    args = build_parser().parse_args()
    args.function(args)


if __name__ == "__main__":
    main()
