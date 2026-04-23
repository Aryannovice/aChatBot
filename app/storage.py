import json
import os
from typing import List, Dict

CHAT_FILE = "data/chats.json"


def save_chat_record(record: Dict) -> None:
    """Append a chat record to the JSON file safely."""
    records = get_chat_records(limit=None)  # load all existing
    records.append(record)

    os.makedirs(os.path.dirname(CHAT_FILE), exist_ok=True)
    with open(CHAT_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, default=str)


def get_chat_records(limit: int = 50) -> List[Dict]:
    """Return the most recent chat records, up to `limit`."""
    if not os.path.exists(CHAT_FILE):
        return []

    try:
        with open(CHAT_FILE, "r", encoding="utf-8") as f:
            records = json.load(f)
            if not isinstance(records, list):
                return []
    except (json.JSONDecodeError, OSError):
        # Handle invalid JSON or read errors gracefully
        return []

    return records[-limit:] if limit else records
