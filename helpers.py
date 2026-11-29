import os
import shutil
from typing import List, Optional

def clean_temp_directories(paths: List[str]) -> int:
    """Removes list of directories and returns count of successes."""
    count = 0
    for path in paths:
        if os.path.exists(path) and os.path.isdir(path):
            try:
                shutil.rmtree(path)
                count += 1
            except OSError:
                continue
    return count

def ensure_directory_structure(paths: List[str]) -> None:
    """Ensures all provided paths exist as directories."""
    for path in paths:
        os.makedirs(path, exist_ok=True)

def format_path_list(paths: List[str]) -> List[str]:
    """Normalizes path strings for system consistency."""
    return [os.path.normpath(p) for p in paths]

class FileSystemHelper:
    """Helper for robust filesystem operations."""
    @staticmethod
    def get_file_size_mb(filepath: str) -> float:
        if not os.path.isfile(filepath):
            return 0.0
        return os.path.getsize(filepath) / (1024 * 1024)