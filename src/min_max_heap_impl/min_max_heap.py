"""A min-max heap (interval heap) - built from scratch - storing
values in a single array where alternating *levels* act as either
a min-heap or a max-heap: level 0 (the root) is a min level,
level 1 is a max level, level 2 is a min level again, and so on.
Every node on a min level is less than or equal to all of its
descendants, and every node on a max level is greater than or
equal to all of its descendants - which is what makes both
`find_min` and `find_max` O(1): the minimum is always the root,
and the maximum is always one of the root's two children (or the
root itself, if there is only one element).

Inserting a new value at the end of the array and "pushing it up"
compares it first against its parent to decide whether it belongs
among the min-level or max-level nodes on its path, then bubbles
it up by comparing against *grandparents* (not parents) from then
on, since a node only needs to beat other nodes on levels of the
same kind to maintain the invariant.

Removing the min or the max replaces the removed slot with the
heap's last element and "trickles it down": at each step, it
finds the smallest (or largest) among the node's own children and
grandchildren, and if that value violates the min/max invariant,
swaps it in - checking one extra level down (grandchildren, not
just children) is what distinguishes this from an ordinary binary
heap's trickle-down and is required for the min-max heap's
alternating-level structure to stay valid.
"""

from __future__ import annotations

__all__ = ["MinMaxHeap"]


def _parent(i: int) -> int:
    return (i - 1) // 2


def _grandparent(i: int) -> int:
    return _parent(_parent(i))


def _is_min_level(i: int) -> bool:
    level = (i + 1).bit_length() - 1
    return level % 2 == 0


class MinMaxHeap:
    """A multiset of values supporting O(1) `find_min`/`find_max`
    and O(log n) `insert`/`extract_min`/`extract_max`."""

    def __init__(self) -> None:
        self._data: list[int] = []

    def __len__(self) -> int:
        return len(self._data)

    def is_empty(self) -> bool:
        return not self._data

    def insert(self, value: int) -> None:
        self._data.append(value)
        self._push_up(len(self._data) - 1)

    def _push_up(self, i: int) -> None:
        if i == 0:
            return

        parent = _parent(i)

        if _is_min_level(i):
            if self._data[i] > self._data[parent]:
                self._swap(i, parent)
                self._push_up_max(parent)
            else:
                self._push_up_min(i)
        else:
            if self._data[i] < self._data[parent]:
                self._swap(i, parent)
                self._push_up_min(parent)
            else:
                self._push_up_max(i)

    def _push_up_min(self, i: int) -> None:
        while i > 2:
            grandparent = _grandparent(i)
            if self._data[i] < self._data[grandparent]:
                self._swap(i, grandparent)
                i = grandparent
            else:
                break

    def _push_up_max(self, i: int) -> None:
        while i > 2:
            grandparent = _grandparent(i)
            if self._data[i] > self._data[grandparent]:
                self._swap(i, grandparent)
                i = grandparent
            else:
                break

    def find_min(self) -> int:
        if not self._data:
            raise IndexError("find_min on an empty heap")
        return self._data[0]

    def find_max(self) -> int:
        if not self._data:
            raise IndexError("find_max on an empty heap")
        if len(self._data) == 1:
            return self._data[0]
        if len(self._data) == 2:
            return self._data[1]
        return max(self._data[1], self._data[2])

    def extract_min(self) -> int:
        if not self._data:
            raise IndexError("extract_min on an empty heap")

        minimum = self._data[0]
        last = self._data.pop()
        if self._data:
            self._data[0] = last
            self._trickle_down_min(0)
        return minimum

    def extract_max(self) -> int:
        if not self._data:
            raise IndexError("extract_max on an empty heap")

        if len(self._data) == 1:
            return self._data.pop()

        max_index = 1 if len(self._data) == 2 or self._data[1] >= self._data[2] else 2
        maximum = self._data[max_index]
        last = self._data.pop()

        if max_index < len(self._data):
            self._data[max_index] = last
            self._trickle_down_max(max_index)

        return maximum

    def _children_and_grandchildren(self, i: int) -> list[int]:
        n = len(self._data)
        candidates = []
        for child in (2 * i + 1, 2 * i + 2):
            if child < n:
                candidates.append(child)
                for grandchild in (2 * child + 1, 2 * child + 2):
                    if grandchild < n:
                        candidates.append(grandchild)
        return candidates

    def _trickle_down_min(self, i: int) -> None:
        while True:
            descendants = self._children_and_grandchildren(i)
            if not descendants:
                return

            smallest = min(descendants, key=lambda index: self._data[index])
            is_grandchild = smallest > 2 * i + 2

            if is_grandchild:
                if self._data[smallest] < self._data[i]:
                    self._swap(smallest, i)
                    parent = _parent(smallest)
                    if self._data[smallest] > self._data[parent]:
                        self._swap(smallest, parent)
                    i = smallest
                else:
                    return
            else:
                if self._data[smallest] < self._data[i]:
                    self._swap(smallest, i)
                return

    def _trickle_down_max(self, i: int) -> None:
        while True:
            descendants = self._children_and_grandchildren(i)
            if not descendants:
                return

            largest = max(descendants, key=lambda index: self._data[index])
            is_grandchild = largest > 2 * i + 2

            if is_grandchild:
                if self._data[largest] > self._data[i]:
                    self._swap(largest, i)
                    parent = _parent(largest)
                    if self._data[largest] < self._data[parent]:
                        self._swap(largest, parent)
                    i = largest
                else:
                    return
            else:
                if self._data[largest] > self._data[i]:
                    self._swap(largest, i)
                return

    def _swap(self, i: int, j: int) -> None:
        self._data[i], self._data[j] = self._data[j], self._data[i]
