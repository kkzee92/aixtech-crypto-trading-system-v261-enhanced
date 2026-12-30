"""Immutable audit logger with HMAC-style chaining (v261)."""

import hashlib
import json
from datetime import datetime
from typing import Any, Dict


class AuditLogger:
    """Append-only audit with hash chaining for integrity."""

    def __init__(self):
        self.prev_hash = "0" * 64

    def log_event(self, event_type: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        entry = {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "event": event_type,
            "payload": payload,
            "prev_hash": self.prev_hash,
            "version": "v261",
        }
        content = json.dumps(entry, sort_keys=True).encode()
        entry_hash = hashlib.sha256(content).hexdigest()
        entry["hash"] = entry_hash
        self.prev_hash = entry_hash
        # In production research: append to immutable store (e.g., signed log)
        return entry
