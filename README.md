# min-max-heap-impl

A min-max heap (interval heap) - built entirely from scratch -
answering `find_min` and `find_max` in O(1) and
`insert`/`extract_min`/`extract_max` in O(log n), without keeping
two separate heaps in sync.

## Decisions worth knowing

- **Alternating levels act as either a min-heap or a max-heap**:
  level 0 (the root) is a min level, level 1 is a max level, level
  2 is a min level again, and so on. Every node on a min level is
  less than or equal to all of its descendants, and every node on
  a max level is greater than or equal to all of its descendants -
  which is what makes the minimum always the root, and the maximum
  always one of the root's two children.
- **Insertion first compares the new value against its parent**
  to decide whether it belongs among the min-level or max-level
  nodes on its path, then bubbles up by comparing against
  *grandparents* (not parents) from then on, since a node only
  needs to beat other nodes on levels of the same kind to maintain
  the invariant.
- **Removal's trickle-down looks one level further than an
  ordinary binary heap's**: it finds the smallest (or largest)
  among a node's own children *and grandchildren*, and if that
  value violates the invariant, swaps it in - and if the winner
  was a grandchild, also checks it against its own immediate
  parent afterward, since promoting a grandchild past its parent
  could otherwise invert their min/max relationship.
- **`find_max` on a one- or two-element heap is a special case**:
  with one element the root is both the min and the max, and with
  two elements the only other element (index 1) is the max by
  definition, since there is no index 2 to compare it against.

## Usage

```python
from min_max_heap_impl import MinMaxHeap

readings = MinMaxHeap()
for value in [68, 72, 65, 90, 71]:
    readings.insert(value)

readings.find_min()     # 65
readings.find_max()     # 90
readings.extract_min()  # 65, removed
```

## Tests

`pytest` (10 tests) plus an end-to-end demo: a sensor-readings
min/max-tracking scenario, full-drain tests via both
`extract_min` (ascending) and `extract_max` (descending), one-
and two-element edge cases, and 50 random trials (100 mixed
operations each) matched against Python's own `min()`/`max()` on
an independently tracked reference list.

- `test_many_random_operations_match_python_builtins` is the
  strongest available correctness check - confirming every
  operation agrees with Python's own built-ins across many random
  sequences, which exercises both the push-up-on-insert and the
  grandchild-aware trickle-down-on-removal logic under varied
  conditions.

## Known limitations

- No `decrease_key` or arbitrary-element removal - only the
  current min and max can be removed directly.
- Built on a plain Python list with index arithmetic rather than
  a more cache-friendly or memory-packed array representation.
