import json
import os
from typing import Any, Dict, Optional

def load_json_file(path: str) -> Dict[str, Any]:
    """Reads and parses a JSON file from disk."""
    if not os.path.exists(path):
        return {}
    with open(path, 'r', encoding='utf-8') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}

def save_json_file(path: str, data: Dict[str, Any]) -> bool:
    """Serializes data to a JSON file."""
    try:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
        return True
    except (IOError, TypeError):
        return False

def chunk_list(data: list, size: int):
    """Yields successive chunks from a list."""
    for i in range(0, len(data), size):
        yield data[i:i + size]

def get_env_variable(key: str, default: Optional[str] = None) -> str:
    """Fetches environment variable with fallback."""
    return os.environ.get(key, default) if default is not None else os.environ.get(key, '')