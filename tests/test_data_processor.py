"""Tests for data_processor module."""

import pytest

from src.data_processor import (
    chunk,
    deep_merge,
    dot_product,
    flatten,
    frequency_count,
    group_by,
    invert_dict,
    merge_dicts,
    partition,
    sliding_window,
    transpose,
    unique_ordered,
)


class TestFlatten:
    def test_flat_list(self):
        assert flatten([1, 2, 3]) == [1, 2, 3]

    def test_nested_list(self):
        assert flatten([1, [2, 3], [4, [5, 6]]]) == [1, 2, 3, 4, 5, 6]

    def test_deeply_nested(self):
        assert flatten([[[1]], [[2]], [[3]]]) == [1, 2, 3]

    def test_empty(self):
        assert flatten([]) == []

    def test_mixed_types(self):
        assert flatten([1, ["a", 2], [True]]) == [1, "a", 2, True]


class TestChunk:
    def test_even_split(self):
        assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]

    def test_uneven_split(self):
        assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]

    def test_single_element_chunks(self):
        assert chunk([1, 2, 3], 1) == [[1], [2], [3]]

    def test_chunk_larger_than_list(self):
        assert chunk([1, 2], 5) == [[1, 2]]

    def test_empty_list(self):
        assert chunk([], 3) == []

    def test_invalid_size(self):
        with pytest.raises(ValueError, match="positive"):
            chunk([1], 0)


class TestUniqueOrdered:
    def test_with_duplicates(self):
        assert unique_ordered([1, 2, 2, 3, 1, 4]) == [1, 2, 3, 4]

    def test_no_duplicates(self):
        assert unique_ordered([1, 2, 3]) == [1, 2, 3]

    def test_empty(self):
        assert unique_ordered([]) == []

    def test_all_same(self):
        assert unique_ordered([5, 5, 5]) == [5]


class TestGroupBy:
    def test_group_by_key(self):
        result = group_by([1, 2, 3, 4, 5, 6], lambda x: x % 2)
        assert result == {1: [1, 3, 5], 0: [2, 4, 6]}

    def test_group_strings_by_length(self):
        result = group_by(["a", "bb", "cc", "ddd"], len)
        assert result == {1: ["a"], 2: ["bb", "cc"], 3: ["ddd"]}

    def test_empty(self):
        assert group_by([], lambda x: x) == {}


class TestMergeDicts:
    def test_merge_two(self):
        assert merge_dicts({"a": 1}, {"b": 2}) == {"a": 1, "b": 2}

    def test_merge_with_override(self):
        assert merge_dicts({"a": 1}, {"a": 2}) == {"a": 2}

    def test_merge_empty(self):
        assert merge_dicts({}, {"a": 1}) == {"a": 1}

    def test_merge_three(self):
        assert merge_dicts({"a": 1}, {"b": 2}, {"c": 3}) == {"a": 1, "b": 2, "c": 3}


class TestDeepMerge:
    def test_shallow_merge(self):
        assert deep_merge({"a": 1}, {"b": 2}) == {"a": 1, "b": 2}

    def test_nested_merge(self):
        base = {"a": {"x": 1, "y": 2}}
        override = {"a": {"y": 3, "z": 4}}
        assert deep_merge(base, override) == {"a": {"x": 1, "y": 3, "z": 4}}

    def test_override_non_dict(self):
        assert deep_merge({"a": 1}, {"a": {"nested": True}}) == {"a": {"nested": True}}

    def test_empty(self):
        assert deep_merge({}, {"a": 1}) == {"a": 1}


class TestInvertDict:
    def test_basic(self):
        assert invert_dict({"a": 1, "b": 2}) == {1: "a", 2: "b"}

    def test_empty(self):
        assert invert_dict({}) == {}


class TestFrequencyCount:
    def test_basic(self):
        assert frequency_count([1, 2, 2, 3, 3, 3]) == {1: 1, 2: 2, 3: 3}

    def test_empty(self):
        assert frequency_count([]) == {}

    def test_strings(self):
        assert frequency_count(["a", "b", "a"]) == {"a": 2, "b": 1}


class TestSlidingWindow:
    def test_basic(self):
        assert sliding_window([1, 2, 3, 4, 5], 3) == [[1, 2, 3], [2, 3, 4], [3, 4, 5]]

    def test_window_equals_list(self):
        assert sliding_window([1, 2, 3], 3) == [[1, 2, 3]]

    def test_window_larger_than_list(self):
        assert sliding_window([1, 2], 5) == [[1, 2]]

    def test_empty(self):
        assert sliding_window([], 3) == []

    def test_invalid_size(self):
        with pytest.raises(ValueError, match="positive"):
            sliding_window([1], 0)


class TestPartition:
    def test_even_odd(self):
        evens, odds = partition([1, 2, 3, 4, 5], lambda x: x % 2 == 0)
        assert evens == [2, 4]
        assert odds == [1, 3, 5]

    def test_all_true(self):
        t, f = partition([2, 4, 6], lambda x: x % 2 == 0)
        assert t == [2, 4, 6]
        assert f == []

    def test_empty(self):
        t, f = partition([], lambda x: True)
        assert t == []
        assert f == []


class TestTranspose:
    def test_basic(self):
        assert transpose([[1, 2], [3, 4]]) == [[1, 3], [2, 4]]

    def test_rectangular(self):
        assert transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]

    def test_empty(self):
        assert transpose([]) == []


class TestDotProduct:
    def test_basic(self):
        assert dot_product([1, 2, 3], [4, 5, 6]) == 32

    def test_zeros(self):
        assert dot_product([0, 0], [1, 1]) == 0

    def test_mismatched_length(self):
        with pytest.raises(ValueError, match="same length"):
            dot_product([1, 2], [3])
