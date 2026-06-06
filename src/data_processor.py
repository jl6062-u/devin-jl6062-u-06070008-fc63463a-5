"""Data processing and transformation utility functions."""

from collections import Counter
from typing import Any, Callable, Dict, List, Tuple


def flatten(nested: list) -> list:
    result: list = []
    for item in nested:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result


def chunk(lst: list, size: int) -> List[list]:
    if size <= 0:
        raise ValueError("Chunk size must be positive")
    return [lst[i : i + size] for i in range(0, len(lst), size)]


def unique_ordered(lst: list) -> list:
    seen: set = set()
    result: list = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def group_by(items: list, key_func: Callable) -> Dict[Any, list]:
    groups: Dict[Any, list] = {}
    for item in items:
        k = key_func(item)
        groups.setdefault(k, []).append(item)
    return groups


def merge_dicts(*dicts: dict) -> dict:
    result: dict = {}
    for d in dicts:
        result.update(d)
    return result


def deep_merge(base: dict, override: dict) -> dict:
    result = base.copy()
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = value
    return result


def invert_dict(d: dict) -> dict:
    return {v: k for k, v in d.items()}


def frequency_count(items: list) -> Dict[Any, int]:
    return dict(Counter(items))


def sliding_window(lst: list, window_size: int) -> List[list]:
    if window_size <= 0:
        raise ValueError("Window size must be positive")
    if window_size > len(lst):
        return [lst[:]] if lst else []
    return [lst[i : i + window_size] for i in range(len(lst) - window_size + 1)]


def partition(items: list, predicate: Callable[[Any], bool]) -> Tuple[list, list]:
    true_items: list = []
    false_items: list = []
    for item in items:
        if predicate(item):
            true_items.append(item)
        else:
            false_items.append(item)
    return true_items, false_items


def transpose(matrix: List[list]) -> List[list]:
    if not matrix:
        return []
    return [list(row) for row in zip(*matrix)]


def dot_product(v1: List[float], v2: List[float]) -> float:
    if len(v1) != len(v2):
        raise ValueError("Vectors must have the same length")
    return sum(a * b for a, b in zip(v1, v2))
