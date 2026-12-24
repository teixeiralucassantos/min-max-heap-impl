import random

import pytest

from min_max_heap_impl import MinMaxHeap


class TestMinMaxHeap:
    def test_find_min_and_find_max(self):
        heap = MinMaxHeap()
        for value in [5, 3, 8, 1, 9, 2, 7, 4, 6]:
            heap.insert(value)
        assert heap.find_min() == 1
        assert heap.find_max() == 9

    def test_extract_min_and_extract_max_remove_the_right_values(self):
        heap = MinMaxHeap()
        for value in [5, 3, 8, 1, 9]:
            heap.insert(value)
        assert heap.extract_min() == 1
        assert heap.extract_max() == 9
        assert len(heap) == 3

    def test_draining_via_extract_min_yields_sorted_order(self):
        heap = MinMaxHeap()
        values = [5, 3, 8, 1, 9, 2, 7, 4, 6]
        for value in values:
            heap.insert(value)
        drained = [heap.extract_min() for _ in range(len(values))]
        assert drained == sorted(values)

    def test_draining_via_extract_max_yields_reverse_sorted_order(self):
        heap = MinMaxHeap()
        values = [5, 3, 8, 1, 9, 2, 7, 4, 6]
        for value in values:
            heap.insert(value)
        drained = [heap.extract_max() for _ in range(len(values))]
        assert drained == sorted(values, reverse=True)

    def test_a_single_element_heap_has_equal_min_and_max(self):
        heap = MinMaxHeap()
        heap.insert(42)
        assert heap.find_min() == 42
        assert heap.find_max() == 42

    def test_a_two_element_heap_works(self):
        heap = MinMaxHeap()
        heap.insert(5)
        heap.insert(1)
        assert heap.find_min() == 1
        assert heap.find_max() == 5

    def test_find_min_on_an_empty_heap_raises(self):
        with pytest.raises(IndexError):
            MinMaxHeap().find_min()

    def test_extract_max_on_an_empty_heap_raises(self):
        with pytest.raises(IndexError):
            MinMaxHeap().extract_max()

    def test_duplicate_values_are_all_preserved(self):
        heap = MinMaxHeap()
        for value in [3, 3, 3]:
            heap.insert(value)
        assert len(heap) == 3
        assert heap.extract_min() == 3
        assert heap.extract_min() == 3
        assert heap.extract_min() == 3


class TestRandomStressAgainstPythonMinMax:
    def test_many_random_operations_match_python_builtins(self):
        """The core correctness property: find_min, find_max,
        extract_min, and extract_max must all match Python's own
        min()/max() on an independently tracked reference list,
        across many random sequences of mixed operations, which
        exercises both push-up (on insert) and the grandchild-
        aware trickle-down (on removal) under varied conditions."""
        rng = random.Random(1)
        for _ in range(50):
            heap = MinMaxHeap()
            reference = []

            for _ in range(100):
                choice = rng.random()
                if choice < 0.5 or not reference:
                    value = rng.randint(0, 1000)
                    heap.insert(value)
                    reference.append(value)
                elif choice < 0.55:
                    assert heap.find_min() == min(reference)
                elif choice < 0.6:
                    assert heap.find_max() == max(reference)
                elif choice < 0.8:
                    expected = min(reference)
                    assert heap.extract_min() == expected
                    reference.remove(expected)
                else:
                    expected = max(reference)
                    assert heap.extract_max() == expected
                    reference.remove(expected)

            drained = []
            while len(heap) > 0:
                drained.append(heap.extract_min())
            assert drained == sorted(reference)
