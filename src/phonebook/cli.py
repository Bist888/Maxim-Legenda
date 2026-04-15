from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .storage import PhonebookStore


def _default_db_path() -> Path:
    return Path.cwd() / ".phonebook.json"


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="phonebook", add_help=True)
    p.add_argument("--db", type=Path, default=_default_db_path(), help="Path to JSON db file")

    sub = p.add_subparsers(dest="cmd", required=True)

    add = sub.add_parser("add", help="Add a contact")
    add.add_argument("name", type=str, help="Contact name")
    add.add_argument("phone", type=str, help="Phone number")
    add.add_argument("--email", type=str, default=None, help="Email (optional)")

    ls = sub.add_parser("list", help="List contacts")

    find = sub.add_parser("find", help="Search contacts (name/phone/email)")
    find.add_argument("query", type=str, help="Search query")

    upd = sub.add_parser("update", help="Update contact fields")
    upd.add_argument("id", type=int, help="Contact id")
    upd.add_argument("--name", type=str, default=None)
    upd.add_argument("--phone", type=str, default=None)
    upd.add_argument("--email", type=str, default=None)
    upd.add_argument("--clear-email", action="store_true", help="Remove email from contact")

    rm = sub.add_parser("remove", help="Remove a contact")
    rm.add_argument("id", type=int, help="Contact id")

    ex = sub.add_parser("export", help="Export all contacts to CSV")
    ex.add_argument("path", type=Path, help="Output CSV file path")

    sub.add_parser("stats", help="Show statistics")
    sub.add_parser("version", help="Show version")

    return p


def _print_contact(c) -> None:
    email = f" <{c.email}>" if c.email else ""
    print(f"#{c.id} {c.name} — {c.phone}{email}")


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    store = PhonebookStore(args.db)

    try:
        if args.cmd == "add":
            c = store.add_contact(args.name, args.phone, args.email)
            print("Added:")
            _print_contact(c)
            return 0

        if args.cmd == "list":
            contacts = sorted(store.list_contacts(), key=lambda x: x.id)
            if not contacts:
                print("(no contacts)")
                return 0
            for c in contacts:
                _print_contact(c)
            return 0

        if args.cmd == "find":
            results = list(store.iter_search(args.query))
            if not results:
                print("(no matches)")
                return 0
            for c in results:
                _print_contact(c)
            return 0

        if args.cmd == "update":
            c = store.update(
                args.id,
                name=args.name,
                phone=args.phone,
                email=args.email,
                clear_email=args.clear_email,
            )
            print("Updated:")
            _print_contact(c)
            return 0

        if args.cmd == "remove":
            store.remove(args.id)
            print(f"Removed contact #{args.id}")
            return 0

        if args.cmd == "export":
            store.export_csv(args.path)
            print(f"Exported to {args.path}")
            return 0

        if args.cmd == "stats":
            s = store.stats()
            print(f"Total:      {s.total}")
            print(f"With email: {s.with_email}")
            return 0

        if args.cmd == "version":
            print("phonebook 1.0.0")
            return 0

        print("Unknown command", file=sys.stderr)
        return 2
    except KeyError as e:
        print(str(e), file=sys.stderr)
        return 1

