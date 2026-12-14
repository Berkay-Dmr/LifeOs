from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime

from app.utils.time import utc_now


@dataclass
class ChatSession:
    id: str
    title: str
    created_at: datetime = field(default_factory=utc_now)
    updated_at: datetime = field(default_factory=utc_now)


@dataclass
class ChatMessage:
    id: str
    session_id: str
    role: str  # user | assistant
    content: str
    created_at: datetime = field(default_factory=utc_now)
