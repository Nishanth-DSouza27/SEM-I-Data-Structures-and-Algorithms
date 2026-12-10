"""
Module: ds/algorithms.py
Concepts:
1. Searching Algorithms (Linear Search vs. Binary Search) (CLO3)
2. Sorting Algorithms (Bubble Sort, Selection Sort, Insertion Sort) (CLO3)
3. Efficiency Analysis: Iterative vs. Recursive Budget Summation (CLO1)

All algorithms track their exact comparison counts, swaps/shifts, and execution steps
for clear educational visualization.
"""

import time


def _val(item, key):
    """Typed comparison value: numbers compare numerically, text case-insensitively."""
    v = item.get(key, '')
    if isinstance(v, (int, float)):
        return float(v)
    t = str(v).strip()
    try:
        return float(t.replace('$', '').replace('₹', '').replace(',', ''))
    except ValueError:
        return t.lower()


def _before(a, b, reverse=False):
    """True when a must come strictly before b in the requested order."""
    return a > b if reverse else a < b


# ==============================================================================
# SECTION 1: SEARCHING ALGORITHMS
# ==============================================================================

def linear_search(items, target_name):
    """
    Search for a guest/record by name using Linear Search.
    Inspects each item sequentially from index 0 to n-1.
    
    Time Complexity:
    - Best Case: O(1) [item is at index 0]
    - Average Case: O(n)
    - Worst Case: O(n) [item is at end or absent]
    Space Complexity: O(1)
    
    :param items: List of dict records with 'name' key
    :param target_name: Name string to find
    :return: (found_item, index, comparisons_count, step_logs)
    """
    target = target_name.strip().lower()
    comparisons = 0
    step_logs = []

    for idx, item in enumerate(items):
        comparisons += 1
        curr_name = item.get('name', '').strip()
        curr_lower = curr_name.lower()

        if curr_lower == target:
            step_logs.append({
                'step': comparisons,
                'index': idx,
                'candidate': curr_name,
                'result': "MATCH FOUND",
                'note': f"Compared target '{target_name}' with '{curr_name}'. Match! Search concludes."
            })
            return item, idx, comparisons, step_logs

        step_logs.append({
            'step': comparisons,
            'index': idx,
            'candidate': curr_name,
            'result': "No Match",
            'note': f"Compared target '{target_name}' with '{curr_name}'. Target not matched; advancing to next index."
        })

    step_logs.append({
        'step': comparisons + 1,
        'index': -1,
        'candidate': "None",
        'result': "EXHAUSTED",
        'note': f"Scanned all {len(items)} elements. Target '{target_name}' not found."
    })
    return None, -1, comparisons, step_logs


def binary_search(sorted_items, target_name):
    """
    Search for a guest/record in a PRE-SORTED list using Binary Search.
    Repeatedly divides the search interval in half.
    
    Time Complexity:
    - Best Case: O(1) [item is right at middle]
    - Average Case: O(log n)
    - Worst Case: O(log n)
    Space Complexity: O(1)
    
    :param sorted_items: List of dict records sorted alphabetically by 'name'
    :param target_name: Name string to find
    :return: (found_item, index, comparisons_count, step_logs)
    """
    target = target_name.strip().lower()
    low = 0
    high = len(sorted_items) - 1
    comparisons = 0
    step_logs = []

    while low <= high:
        comparisons += 1
        mid = (low + high) // 2
        curr_name = sorted_items[mid].get('name', '').strip()
        curr_lower = curr_name.lower()

        if curr_lower == target:
            step_logs.append({
                'step': comparisons,
                'low': low,
                'mid': mid,
                'high': high,
                'candidate': curr_name,
                'action': f"Match! '{target_name}' found at midpoint index {mid}.",
                'decision': "Found"
            })
            return sorted_items[mid], mid, comparisons, step_logs

        elif curr_lower < target:
            step_logs.append({
                'step': comparisons,
                'low': low,
                'mid': mid,
                'high': high,
                'candidate': curr_name,
                'action': f"'{curr_name}' < '{target_name}'. Target must be in RIGHT half.",
                'decision': f"Adjust low from {low} to {mid + 1}"
            })
            low = mid + 1
        else:
            step_logs.append({
                'step': comparisons,
                'low': low,
                'mid': mid,
                'high': high,
                'candidate': curr_name,
                'action': f"'{curr_name}' > '{target_name}'. Target must be in LEFT half.",
                'decision': f"Adjust high from {high} to {mid - 1}"
            })
            high = mid - 1

    step_logs.append({
        'step': comparisons + 1,
        'low': low,
        'mid': -1,
        'high': high,
        'candidate': "None",
        'action': f"Search window empty (low > high). Target '{target_name}' not present.",
        'decision': "Not Found"
    })
    return None, -1, comparisons, step_logs


# ==============================================================================
# SECTION 2: SORTING ALGORITHMS
# ==============================================================================

def bubble_sort(items, key='name', reverse=False):
    """
    Sort records using Bubble Sort.
    Compares adjacent pairs and swaps them if they are in the wrong order.
    
    Time Complexity:
    - Best Case: O(n) [already sorted list with early exit]
    - Average Case: O(n^2)
    - Worst Case: O(n^2) [reverse sorted list]
    Space Complexity: O(1) in-place auxiliary space
    """
    arr = [dict(x) for x in items]
    n = len(arr)
    comparisons = 0
    swaps = 0

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            comparisons += 1
            val_a = _val(arr[j], key)
            val_b = _val(arr[j + 1], key)

            if _before(val_b, val_a, reverse):
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
                swapped = True

        if not swapped:
            break

    return arr, comparisons, swaps


def selection_sort(items, key='name', reverse=False):
    """
    Sort records using Selection Sort.
    Repeatedly finds minimum element from the unsorted subarray and puts it at beginning.
    
    Time Complexity:
    - Best, Average, Worst Case: O(n^2)
    Space Complexity: O(1) auxiliary space
    """
    arr = [dict(x) for x in items]
    n = len(arr)
    comparisons = 0
    swaps = 0

    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            comparisons += 1
            val_j = _val(arr[j], key)
            val_min = _val(arr[min_idx], key)

            if _before(val_j, val_min, reverse):
                min_idx = j

        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            swaps += 1

    return arr, comparisons, swaps


def insertion_sort(items, key='name', reverse=False):
    """
    Sort records using Insertion Sort.
    Builds sorted array one element at a time by shifting elements that are greater.
    
    Time Complexity:
    - Best Case: O(n) [already sorted]
    - Average Case: O(n^2)
    - Worst Case: O(n^2) [reverse sorted]
    Space Complexity: O(1) auxiliary space
    """
    arr = [dict(x) for x in items]
    n = len(arr)
    comparisons = 0
    shifts = 0

    for i in range(1, n):
        current_item = arr[i]
        val_curr = _val(current_item, key)
        j = i - 1

        while j >= 0:
            comparisons += 1
            val_j = _val(arr[j], key)
            if _before(val_curr, val_j, reverse):
                arr[j + 1] = arr[j]
                shifts += 1
                j -= 1
            else:
                break

        arr[j + 1] = current_item

    return arr, comparisons, shifts


# ==============================================================================
# SECTION 2B: MERGE SORT & QUICK SORT (CLO3, divide-and-conquer)
# ==============================================================================

def merge_sort(items, key='name', reverse=False):
    """
    Sort records using Merge Sort (divide and conquer, stable).
    Split in halves, sort each half recursively, then merge the two sorted halves.

    Time Complexity: Best / Average / Worst = O(n log n)
    Space Complexity: O(n) auxiliary arrays

    :return: (sorted_list, comparisons, moves)
    """
    arr = [dict(x) for x in items]
    counter = {'cmp': 0, 'mov': 0}

    def _sort(a):
        if len(a) <= 1:
            return a
        mid = len(a) // 2
        left = _sort(a[:mid])
        right = _sort(a[mid:])
        merged = []
        i = j = 0
        while i < len(left) and j < len(right):
            counter['cmp'] += 1
            # take from right only if it must come strictly first (keeps sort stable)
            if _before(_val(right[j], key), _val(left[i], key), reverse):
                merged.append(right[j])
                j += 1
            else:
                merged.append(left[i])
                i += 1
            counter['mov'] += 1
        while i < len(left):
            merged.append(left[i]); i += 1; counter['mov'] += 1
        while j < len(right):
            merged.append(right[j]); j += 1; counter['mov'] += 1
        return merged

    return _sort(arr), counter['cmp'], counter['mov']


def quick_sort(items, key='name', reverse=False):
    """
    Sort records using Quick Sort (in-place partitioning, median-of-ends pivot choice
    via the middle element to avoid worst case on already sorted data).

    Time Complexity: Best / Average = O(n log n), Worst = O(n^2)
    Space Complexity: O(log n) recursion stack

    :return: (sorted_list, comparisons, swaps)
    """
    arr = [dict(x) for x in items]
    counter = {'cmp': 0, 'swp': 0}

    def _partition(lo, hi):
        mid = (lo + hi) // 2
        arr[mid], arr[hi] = arr[hi], arr[mid]          # move pivot to the end
        counter['swp'] += 1
        pivot = _val(arr[hi], key)
        i = lo
        for j in range(lo, hi):
            counter['cmp'] += 1
            if _before(_val(arr[j], key), pivot, reverse):
                arr[i], arr[j] = arr[j], arr[i]
                counter['swp'] += 1
                i += 1
        arr[i], arr[hi] = arr[hi], arr[i]
        counter['swp'] += 1
        return i

    def _qs(lo, hi):
        if lo < hi:
            p = _partition(lo, hi)
            _qs(lo, p - 1)
            _qs(p + 1, hi)

    _qs(0, len(arr) - 1)
    return arr, counter['cmp'], counter['swp']


SORT_ALGORITHMS = {
    'merge': ('Merge Sort', merge_sort, 'O(n log n)', 'moves'),
}


def run_sort(algo, items, key, reverse=False):
    """Run one named sort and return a result dict with timing."""
    name, fn, cx, op_label = SORT_ALGORITHMS.get(algo, SORT_ALGORITHMS['merge'])
    t0 = time.perf_counter_ns()
    out, cmp_, ops = fn(items, key=key, reverse=reverse)
    t1 = time.perf_counter_ns()
    return {'algo': algo, 'name': name, 'complexity': cx, 'op_label': op_label,
            'sorted': out, 'comparisons': cmp_, 'ops': ops,
            'time_us': round((t1 - t0) / 1000.0, 2)}


def compare_all_sorts(items, key, reverse=False):
    """Run every sort on the same data (comparison table for the Data Lab)."""
    rows = []
    for algo in SORT_ALGORITHMS:
        r = run_sort(algo, items, key, reverse)
        rows.append({k: r[k] for k in ('algo', 'name', 'complexity', 'op_label',
                                       'comparisons', 'ops', 'time_us')})
    return rows


# ==============================================================================
# SECTION 2C: FIELD-BASED SEARCHING (works on any field of any dataset)
# ==============================================================================

def linear_search_field(items, key, target):
    """
    Linear search on any field. Scans index 0..n-1 until the first match.
    Time: O(n) | Space: O(1)
    :return: (item, index, comparisons, steps, time_us)
    """
    t = _val({key: target}, key)
    steps, cmp_ = [], 0
    t0 = time.perf_counter_ns()
    found, idx = None, -1
    for i, it in enumerate(items):
        cmp_ += 1
        cur = _val(it, key)
        hit = (cur == t)
        steps.append({'step': cmp_, 'index': i, 'candidate': str(it.get(key, '')),
                      'note': 'Match found - stop.' if hit else 'Not a match - move to next index.'})
        if hit:
            found, idx = it, i
            break
    us = round((time.perf_counter_ns() - t0) / 1000.0, 2)
    if found is None:
        steps.append({'step': cmp_ + 1, 'index': -1, 'candidate': '-',
                      'note': f'Scanned all {len(items)} records - not found.'})
    return found, idx, cmp_, steps, us


def binary_search_field(sorted_items, key, target):
    """
    Binary search on any field. REQUIRES sorted_items sorted ascending by `key`.
    Time: O(log n) | Space: O(1)
    :return: (item, index, comparisons, steps, time_us)
    """
    t = _val({key: target}, key)
    lo, hi, cmp_, steps = 0, len(sorted_items) - 1, 0, []
    t0 = time.perf_counter_ns()
    found, idx = None, -1
    while lo <= hi:
        cmp_ += 1
        mid = (lo + hi) // 2
        cur = _val(sorted_items[mid], key)
        shown = str(sorted_items[mid].get(key, ''))
        if cur == t:
            steps.append({'step': cmp_, 'index': mid, 'candidate': shown,
                          'note': f'low={lo}, high={hi}, mid={mid}: match found.'})
            found, idx = sorted_items[mid], mid
            break
        elif cur < t:
            steps.append({'step': cmp_, 'index': mid, 'candidate': shown,
                          'note': f'low={lo}, high={hi}, mid={mid}: value is smaller - search RIGHT half.'})
            lo = mid + 1
        else:
            steps.append({'step': cmp_, 'index': mid, 'candidate': shown,
                          'note': f'low={lo}, high={hi}, mid={mid}: value is larger - search LEFT half.'})
            hi = mid - 1
    us = round((time.perf_counter_ns() - t0) / 1000.0, 2)
    if found is None:
        steps.append({'step': cmp_ + 1, 'index': -1, 'candidate': '-',
                      'note': 'Window empty (low > high) - not found.'})
    return found, idx, cmp_, steps, us


def lower_bound(sorted_items, key, target):
    """First index whose value >= target (binary search, O(log n))."""
    lo, hi = 0, len(sorted_items)
    while lo < hi:
        mid = (lo + hi) // 2
        if _val(sorted_items[mid], key) < target:
            lo = mid + 1
        else:
            hi = mid
    return lo


def upper_bound(sorted_items, key, target):
    """First index whose value > target (binary search, O(log n))."""
    lo, hi = 0, len(sorted_items)
    while lo < hi:
        mid = (lo + hi) // 2
        if _val(sorted_items[mid], key) <= target:
            lo = mid + 1
        else:
            hi = mid
    return lo


# ==============================================================================
# SECTION 2D: DATA ANALYSIS WORKFLOW  (load -> validate -> sort -> search -> report)
# ==============================================================================

def validate_records(records, num_key, id_key):
    """
    Cleaning step: drop records with a missing/non-numeric value and duplicate IDs.
    Time: O(n) using a seen-set.
    :return: (clean_records, removed_list)
    """
    clean, removed, seen = [], [], set()
    for r in records:
        ident = str(r.get(id_key, '')).strip().lower()
        raw = r.get(num_key, '')
        try:
            float(str(raw).replace('$', '').replace('₹', '').replace(',', ''))
            numeric_ok = str(raw).strip() != ''
        except ValueError:
            numeric_ok = False
        if not numeric_ok:
            removed.append({'record': r, 'reason': f"missing or invalid '{num_key}'"})
        elif ident in seen:
            removed.append({'record': r, 'reason': f"duplicate '{id_key}'"})
        else:
            seen.add(ident)
            clean.append(r)
    return clean, removed


def run_analysis_workflow(records, num_key, id_key, lookup, low, high, top_n=5):
    """
    Full workflow: validate -> merge sort (asc) -> binary search lookup & rank ->
    binary-search range query -> summary statistics.
    """
    result = {'loaded': len(records)}
    clean, removed = validate_records(records, num_key, id_key)
    result['clean'] = len(clean)
    result['removed'] = removed
    if not clean:
        result['error'] = 'No valid records left after validation.'
        return result

    # SORT (merge sort, ascending)
    s = run_sort('merge', clean, num_key, False)
    asc = s['sorted']
    result['sort'] = {'name': s['name'], 'comparisons': s['comparisons'], 'time_us': s['time_us']}
    n = len(asc)
    nums = [_val(r, num_key) for r in asc]

    # SEARCH 1: binary search for a specific value + rank
    result['lookup'] = None
    if lookup not in (None, ''):
        try:
            tv = float(str(lookup).replace('$', '').replace('₹', '').replace(',', ''))
            item, idx, cmp_, steps, us = binary_search_field(asc, num_key, tv)
            lb, ub = lower_bound(asc, num_key, tv), upper_bound(asc, num_key, tv)
            result['lookup'] = {
                'value': tv, 'found': item is not None, 'record': item, 'index': idx,
                'comparisons': cmp_, 'steps': steps, 'time_us': us,
                'rank_high': n - ub + 1 if item is not None else None,   # 1 = highest
                'rank_low': lb + 1 if item is not None else None,        # 1 = lowest
                'count_equal': ub - lb}
        except ValueError:
            result['lookup'] = {'error': f"'{lookup}' is not a number."}

    # SEARCH 2: range query via two binary searches
    result['range'] = None
    if low not in (None, '') and high not in (None, ''):
        try:
            lo_v = float(str(low).replace('$', '').replace('₹', '').replace(',', ''))
            hi_v = float(str(high).replace('$', '').replace('₹', '').replace(',', ''))
            if lo_v > hi_v:
                lo_v, hi_v = hi_v, lo_v
            a, b = lower_bound(asc, num_key, lo_v), upper_bound(asc, num_key, hi_v)
            result['range'] = {'low': lo_v, 'high': hi_v, 'start': a, 'end': b - 1,
                               'records': asc[a:b]}
        except ValueError:
            result['range'] = {'error': 'Range values must be numbers.'}

    # REPORT
    k = max(1, min(int(top_n), n))
    mid = n // 2
    median = nums[mid] if n % 2 else (nums[mid - 1] + nums[mid]) / 2
    result['stats'] = {'count': n, 'min': nums[0], 'max': nums[-1],
                       'average': round(sum(nums) / n, 2), 'median': round(median, 2)}
    result['top'] = list(reversed(asc[-k:]))
    result['bottom'] = asc[:k]
    result['sorted_all'] = asc
    return result


# ==============================================================================
# SECTION 3: EFFICIENCY CONCEPTS (ITERATIVE VS. RECURSIVE)
# ==============================================================================

def iterative_budget_sum(expenses):
    """
    Compute total budget cost using an Iterative for-loop.
    
    Time Complexity: O(n) - One pass over n items.
    Space Complexity: O(1) - Single accumulator variable (no call stack overhead).
    
    :param expenses: List of float values
    :return: float total
    """
    total = 0.0
    for cost in expenses:
        total += cost
    return total


def recursive_budget_sum(expenses, index=0):
    """
    Compute total budget cost using Recursion.
    
    Base Case: If index == len(expenses), return 0.0.
    Recursive Step: return expenses[index] + recursive_budget_sum(expenses, index + 1).
    
    Time Complexity: O(n) - Makes n recursive calls.
    Space Complexity: O(n) - Call stack depth of n frames.
    
    :param expenses: List of float values
    :param index: Current element index
    :return: float total
    """
    # Base case
    if index >= len(expenses):
        return 0.0
    # Recursive step
    return expenses[index] + recursive_budget_sum(expenses, index + 1)


def compare_iterative_vs_recursive(expenses, repetitions=1000):
    """
    Execute both iterative and recursive summation multiple times to get
    accurate microsecond/nanosecond execution times side by side.
    
    :param expenses: List of numbers
    :param repetitions: Number of repeated executions for timing accuracy
    :return: Comparison report dictionary
    """
    n = len(expenses)

    # Iterative benchmark
    t0 = time.perf_counter_ns()
    iter_total = 0.0
    for _ in range(repetitions):
        iter_total = iterative_budget_sum(expenses)
    t1 = time.perf_counter_ns()
    iter_time_ns = (t1 - t0) / repetitions

    # Recursive benchmark
    t2 = time.perf_counter_ns()
    rec_total = 0.0
    for _ in range(repetitions):
        rec_total = recursive_budget_sum(expenses, 0)
    t3 = time.perf_counter_ns()
    rec_time_ns = (t3 - t2) / repetitions

    return {
        'items_count': n,
        'repetitions': repetitions,
        'iterative': {
            'result': round(iter_total, 2),
            'avg_time_ns': round(iter_time_ns, 2),
            'avg_time_us': round(iter_time_ns / 1000.0, 3),
            'time_complexity': "O(n)",
            'space_complexity': "O(1)",
            'stack_frames': 1,
            'summary': "Direct loop iteration with a single scalar accumulator. Memory-efficient, avoids function call overhead."
        },
        'recursive': {
            'result': round(rec_total, 2),
            'avg_time_ns': round(rec_time_ns, 2),
            'avg_time_us': round(rec_time_ns / 1000.0, 3),
            'time_complexity': "O(n)",
            'space_complexity': "O(n)",
            'stack_frames': n + 1,
            'summary': f"Recursive decomposition into head + tail. Allocates {n + 1} stack frames. Demonstrates call stack growth."
        },
        'comparison': (
            f"Both methods yield identical total: ₹{iter_total:,.2f}. "
            f"Iterative executed in ~{round(iter_time_ns / 1000.0, 2)} µs while Recursive took ~{round(rec_time_ns / 1000.0, 2)} µs. "
            f"Recursion carries function call overhead and O(n) call stack memory."
        )
    }
