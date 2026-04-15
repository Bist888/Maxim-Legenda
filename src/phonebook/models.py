from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def normalize_phone(phone: str) -> str:
    keep = []
    for ch in phone.strip():
        if ch.isdigit():
            keep.append(ch)
        elif ch == "+" and not keep:
            keep.append(ch)
    return "".join(keep)


@dataclass(frozen=True, slots=True)
class Contact:
    id: int
    name: str
    phone: str
    email: str | None
    created_at: str

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "created_at": self.created_at,
        }

    @staticmethod
    def from_dict(data: dict) -> "Contact":
        return Contact(
            id=int(data["id"]),
            name=str(data["name"]),
            phone=str(data["phone"]),
            email=data.get("email"),
            created_at=str(data["created_at"]),
        )

