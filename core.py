from typing import Any, Dict, List, Union

def flatten_dict(data: Dict[str, Any], parent_key: str = '', sep: str = '_') -> Dict[str, Any]:
    """Flattens a nested dictionary into a single-level dictionary."""
    items = []
    for key, value in data.items():
        new_key = f"{parent_key}{sep}{key}" if parent_key else key
        if isinstance(value, dict):
            items.extend(flatten_dict(value, new_key, sep=sep).items())
        else:
            items.append((new_key, value))
    return dict(items)

def filter_by_keys(data: List[Dict[str, Any]], keys: List[str]) -> List[Dict[str, Any]]:
    """Filters a list of dictionaries to only include specified keys."""
    return [{k: d[k] for k in keys if k in d} for d in data]

def chunk_list(data: List[Any], size: int) -> List[List[Any]]:
    """Splits a list into smaller lists of fixed size."""
    if size <= 0:
        raise ValueError("Chunk size must be greater than zero")
    return [data[i:i + size] for i in range(0, len(data), size)]

def sanitize_input(data: Any, default: Any = None) -> Any:
    """Returns data if present, otherwise returns a default value."""
    if data is None or data == '':
        return default
    return data