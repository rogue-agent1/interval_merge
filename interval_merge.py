#!/usr/bin/env python3
"""interval_merge — Interval merging and overlap detection. Zero deps."""

def merge_intervals(intervals):
    if not intervals: return []
    intervals = sorted(intervals, key=lambda x: x[0])
    merged = [list(intervals[0])]
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return [tuple(m) for m in merged]

def find_overlaps(intervals):
    events = []
    for i, (s, e) in enumerate(intervals):
        events.append((s, 0, i))  # start
        events.append((e, 1, i))  # end
    events.sort()
    active = set()
    overlaps = []
    for _, kind, idx in events:
        if kind == 0:
            for other in active:
                overlaps.append((other, idx))
            active.add(idx)
        else:
            active.discard(idx)
    return overlaps

def subtract(a, b):
    """Subtract interval b from a, return list of remaining intervals."""
    if b[0] >= a[1] or b[1] <= a[0]: return [a]
    result = []
    if a[0] < b[0]: result.append((a[0], b[0]))
    if a[1] > b[1]: result.append((b[1], a[1]))
    return result

def intersection(a, b):
    start = max(a[0], b[0])
    end = min(a[1], b[1])
    return (start, end) if start < end else None

def coverage(intervals, total_range):
    merged = merge_intervals(intervals)
    covered = sum(e - s for s, e in merged)
    total = total_range[1] - total_range[0]
    return covered / total if total else 0

def main():
    intervals = [(1,3),(2,6),(8,10),(15,18),(17,20),(25,30)]
    print(f"Input:    {intervals}")
    print(f"Merged:   {merge_intervals(intervals)}")
    print(f"Overlaps: {find_overlaps(intervals)}")
    a, b = (1, 10), (5, 15)
    print(f"\n({a[0]},{a[1]}) ∩ ({b[0]},{b[1]}) = {intersection(a, b)}")
    print(f"({a[0]},{a[1]}) - ({b[0]},{b[1]}) = {subtract(a, b)}")
    print(f"Coverage of [0,30]: {coverage(intervals, (0,30)):.1%}")

if __name__ == "__main__":
    main()
