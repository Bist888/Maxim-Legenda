from __future__ import annotations

import csv
import json
from dataclasses import dataclass
from pathlib import Path

from .models import Contact, normalize_phone, utc_now_iso


@dataclass(frozen=True, slots=True)
class PhonebookStats:
    total: int
    with_email: int


class PhonebookStore:
    """
    Minimal file-backed store.
    Uses generator-based search (iterators) to match the course topic.
    """

    def __init__(self, db_path: Path) -> None:
        self._path = db_path

    def _read_raw(self) -> dict:
        if not self._path.exists():
            return {"version": 1, "contacts": []}
        raw = self._path.read_text(encoding="utf-8").strip()
        if not raw:
            return {"version": 1, "contacts": []}
        return json.loads(raw)

    def _write_raw(self, payload: dict) -> None:
        self._path.parent.mkdir(parents=True, exist_ok=True)
        self._path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def list_contacts(self) -> list[Contact]:
        data = self._read_raw()
        return [Contact.from_dict(x) for x in data.get("contacts", [])]

    def iter_search(self, query: str):
        q = query.strip().lower()
        for c in self.list_contacts():
            if q in c.name.lower() or q in c.phone.lower() or (c.email and q in c.email.lower()):
                yield c

    def _next_id(self, contacts: list[Contact]) -> int:
        return (max((c.id for c in contacts), default=0) + 1) if contacts else 1

    def add_contact(self, name: str, phone: str, email: str | None) -> Contact:
        contacts = self.list_contacts()
        new_contact = Contact(
            id=self._next_id(contacts),
            name=name.strip(),
            phone=normalize_phone(phone),
            email=email.strip() if email else None,
            created_at=utc_now_iso(),
        )
        contacts.append(new_contact)
        self._write_raw({"version": 1, "contacts": [c.to_dict() for c in contacts]})
        return new_contact

    def remove(self, contact_id: int) -> None:
        contacts = self.list_contacts()
        new_contacts = [c for c in contacts if c.id != contact_id]
        if len(new_contacts) == len(contacts):
            raise KeyError(f"contact {contact_id} not found")
        self._write_raw({"version": 1, "contacts": [c.to_dict() for c in new_contacts]})

    def update(
        self,
        contact_id: int,
        name: str | None = None,
        phone: str | None = None,
        email: str | None = None,
        clear_email: bool = False,
    ) -> Contact:
        contacts = self.list_contacts()
        updated: list[Contact] = []
        found: Contact | None = None
        for c in contacts:
            if c.id != contact_id:
                updated.append(c)
                continue

            new_email = None if clear_email else (email.strip() if email is not None else c.email)
            found = Contact(
                id=c.id,
                name=name.strip() if name is not None else c.name,
                phone=normalize_phone(phone) if phone is not None else c.phone,
                email=new_email,
                created_at=c.created_at,
            )
            updated.append(found)

        if found is None:
            raise KeyError(f"contact {contact_id} not found")
        self._write_raw({"version": 1, "contacts": [c.to_dict() for c in updated]})
        return found

    def stats(self) -> PhonebookStats:
        contacts = self.list_contacts()
        with_email = sum(1 for c in contacts if bool(c.email))
        return PhonebookStats(total=len(contacts), with_email=with_email)

    def export_csv(self, out_path: Path) -> None:
        contacts = self.list_contacts()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        with out_path.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["id", "name", "phone", "email", "created_at"])
            w.writeheader()
            for c in contacts:
                w.writerow(c.to_dict())

