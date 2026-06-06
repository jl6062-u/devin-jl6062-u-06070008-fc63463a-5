"""File handling utility functions."""

import csv
import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Union


def read_text(filepath: Union[str, Path]) -> str:
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def write_text(filepath: Union[str, Path], content: str) -> None:
    Path(filepath).parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)


def read_json(filepath: Union[str, Path]) -> Any:
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def write_json(filepath: Union[str, Path], data: Any, indent: int = 2) -> None:
    Path(filepath).parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=indent)


def read_lines(filepath: Union[str, Path]) -> List[str]:
    with open(filepath, "r", encoding="utf-8") as f:
        return [line.rstrip("\n") for line in f]


def append_text(filepath: Union[str, Path], content: str) -> None:
    Path(filepath).parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, "a", encoding="utf-8") as f:
        f.write(content)


def file_exists(filepath: Union[str, Path]) -> bool:
    return Path(filepath).is_file()


def get_file_size(filepath: Union[str, Path]) -> int:
    return Path(filepath).stat().st_size


def list_files(
    directory: Union[str, Path],
    pattern: str = "*",
    recursive: bool = False,
) -> List[str]:
    p = Path(directory)
    if recursive:
        return [str(f) for f in p.rglob(pattern) if f.is_file()]
    return [str(f) for f in p.glob(pattern) if f.is_file()]


def get_extension(filepath: Union[str, Path]) -> str:
    return Path(filepath).suffix


def read_csv_as_dicts(filepath: Union[str, Path]) -> List[Dict[str, str]]:
    with open(filepath, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)


def write_csv_from_dicts(
    filepath: Union[str, Path],
    data: List[Dict[str, str]],
    fieldnames: Optional[List[str]] = None,
) -> None:
    if not data:
        return
    Path(filepath).parent.mkdir(parents=True, exist_ok=True)
    if fieldnames is None:
        fieldnames = list(data[0].keys())
    with open(filepath, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)


def safe_delete(filepath: Union[str, Path]) -> bool:
    p = Path(filepath)
    if p.is_file():
        p.unlink()
        return True
    return False


def copy_file(src: Union[str, Path], dst: Union[str, Path]) -> None:
    import shutil

    Path(dst).parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(str(src), str(dst))
