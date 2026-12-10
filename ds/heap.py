"""
Module: ds/heap.py  (Phase 3, CLO3 - basic heap / priority processing)
Array-based binary heap written from scratch (no heapq).

Index maths for a heap stored in a list:
    parent(i) = (i - 1) // 2     left(i) = 2i + 1     right(i) = 2i + 2

Min-Heap: smallest priority value at the root.  Max-Heap: largest at the root.
Time Complexity:  insert O(log n) | extract O(log n) | peek O(1) | build by n inserts O(n log n)
Space Complexity: O(n)
"""

from ds.algorithms import _val


class PriorityHeap:
    def __init__(self, key, is_max=True):
        self.key = key              # record field used as the priority
        self.is_max = is_max
        self.data = []              # the heap array (list of record dicts)
        self.swaps = 0

    # ---- helpers -------------------------------------------------------------
    def _p(self, i):
        return _val(self.data[i], self.key)

    def _higher(self, i, j):
        """True when index i must sit above index j in this heap."""
        a, b = self._p(i), self._p(j)
        return a > b if self.is_max else a < b

    def _swap(self, i, j):
        self.data[i], self.data[j] = self.data[j], self.data[i]
        self.swaps += 1

    def size(self):
        return len(self.data)

    def is_empty(self):
        return not self.data

    def peek(self):
        """Look at the top item without removing it. O(1)."""
        return self.data[0] if self.data else None

    def array_view(self):
        """Priority values in array order (for display)."""
        return [str(self.data[i].get(self.key, '')) for i in range(len(self.data))]

    # ---- operations ----------------------------------------------------------
    def insert(self, record):
        """Add at the end, then sift UP while it beats its parent. O(log n)."""
        self.data.append(dict(record))
        i = len(self.data) - 1
        while i > 0:
            parent = (i - 1) // 2
            if self._higher(i, parent):
                self._swap(i, parent)
                i = parent
            else:
                break

    def extract(self):
        """Remove and return the top item, then sift DOWN the moved last item. O(log n)."""
        if not self.data:
            return None
        top = self.data[0]
        last = self.data.pop()
        if self.data:
            self.data[0] = last
            i, n = 0, len(self.data)
            while True:
                l, r, best = 2 * i + 1, 2 * i + 2, i
                if l < n and self._higher(l, best):
                    best = l
                if r < n and self._higher(r, best):
                    best = r
                if best == i:
                    break
                self._swap(i, best)
                i = best
        return top


def heap_demo(records, key, is_max=True, k=3, process_all=False):
    """
    Build a heap by inserting every record, then extract the top-k
    (or everything when process_all=True = priority processing order).
    Returns a trace of heap arrays after every operation.
    """
    h = PriorityHeap(key, is_max)
    insert_trace, extract_trace = [], []

    for r in records:
        before = h.swaps
        h.insert(r)
        insert_trace.append({'label': f"insert {r.get(key, '')}",
                             'array': h.array_view(), 'swaps': h.swaps - before})
    built = h.array_view()

    count = len(records) if process_all else max(1, min(int(k), len(records)))
    peeked = h.peek()
    out = []
    for i in range(count):
        before = h.swaps
        item = h.extract()
        out.append(item)
        extract_trace.append({'label': f"extract #{i + 1}: {item.get(key, '')}",
                              'array': h.array_view(), 'swaps': h.swaps - before})

    return {'insert_trace': insert_trace, 'extract_trace': extract_trace,
            'built': built, 'peek': peeked, 'result': out,
            'total_swaps': h.swaps, 'kind': 'Max-Heap' if is_max else 'Min-Heap'}
