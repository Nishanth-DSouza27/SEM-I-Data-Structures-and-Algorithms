"""
Activity Selection for resolving conflicts among wedding booking requests.

The greedy strategy selects compatible bookings in order of earliest finish
date, producing the maximum-size set of non-overlapping events.
"""

from datetime import datetime, timedelta

from ds.algorithms import merge_sort


def activity_selection(requests):
    """
    Resolve venue scheduling conflicts among booking requests.

    Booking requests are sorted by earliest end date, then selected when their
    start date is on or after the last selected booking's end date.

    Time Complexity: O(n log n)
    Space Complexity: O(n)
    """
    if not requests:
        return {
            'selected': [],
            'rejected': [],
            'total_scheduled': 0,
            'total_requested': 0,
            'sorted_requests': [],
            'step_logs': [],
            'time_complexity': 'O(n log n)',
            'space_complexity': 'O(n)',
            'explanation': 'No booking requests provided to schedule.'
        }

    normalized = []
    for request in requests:
        item = dict(request)
        start_str = str(item.get('event_date') or item.get('start_date', '2026-10-01')).strip()
        duration = item.get('duration_days')

        try:
            duration_days = max(1, int(duration)) if duration is not None else 1
        except (ValueError, TypeError):
            duration_days = 1
        item['duration_days'] = duration_days

        end_str = item.get('end_date')
        if not end_str:
            try:
                start_date = datetime.strptime(start_str, "%Y-%m-%d")
                end_str = (start_date + timedelta(days=duration_days)).strftime("%Y-%m-%d")
            except Exception:
                end_str = start_str
        item['start_date'] = start_str
        item['end_date'] = str(end_str).strip()
        normalized.append(item)

    sorted_requests, comparison_count, move_count = merge_sort(
        normalized, key='end_date', reverse=False
    )
    step_logs = [{
        'step': 1,
        'action': 'SORT',
        'candidate': f"Sorted {len(sorted_requests)} booking requests by earliest finish date (end_date).",
        'status': 'INFO',
        'reason': (
            f"Used Merge Sort ({comparison_count} comparisons, {move_count} moves). "
            "Sorting by finish time guarantees optimal substructure."
        )
    }]
    selected = []
    rejected = []
    last_selected_end = None

    for step_num, request in enumerate(sorted_requests, start=2):
        request_id = request.get('request_id', 'N/A')
        client = request.get('client_name', 'Client')
        start = request['start_date']
        end = request['end_date']
        interval = f"{start} to {end} ({request['duration_days']}d)"

        if last_selected_end is None:
            selected.append(request)
            last_selected_end = end
            step_logs.append({
                'step': step_num,
                'request_id': request_id,
                'client': client,
                'interval': interval,
                'status': 'SELECTED',
                'action': 'ACCEPT',
                'reason': (
                    f"Earliest finish date in schedule ({end}). Greedily accepted; "
                    f"venue reserved until {end}."
                )
            })
        elif start >= last_selected_end:
            previous_end = last_selected_end
            selected.append(request)
            last_selected_end = end
            step_logs.append({
                'step': step_num,
                'request_id': request_id,
                'client': client,
                'interval': interval,
                'status': 'SELECTED',
                'action': 'ACCEPT',
                'reason': (
                    f"Start date ({start}) is on or after previous booking end date "
                    f"({previous_end}). Compatible without collision."
                )
            })
        else:
            reason = (
                f"Conflict: Event begins on {start}, which overlaps with the prior "
                f"active booking ending on {last_selected_end}."
            )
            rejected_request = dict(request)
            rejected_request['conflict_reason'] = reason
            rejected.append(rejected_request)
            step_logs.append({
                'step': step_num,
                'request_id': request_id,
                'client': client,
                'interval': interval,
                'status': 'REJECTED',
                'action': 'REJECT',
                'reason': reason
            })

    return {
        'selected': selected,
        'rejected': rejected,
        'total_scheduled': len(selected),
        'total_requested': len(requests),
        'sorted_requests': sorted_requests,
        'step_logs': step_logs,
        'time_complexity': 'O(n log n)',
        'space_complexity': 'O(n)',
        'explanation': (
            "The greedy choice of picking activities by earliest finish time is proven optimal "
            "because each choice leaves the maximum remaining time window for subsequent events. "
            "Any optimal solution can be transformed into our greedy schedule without reducing the total count."
        )
    }
