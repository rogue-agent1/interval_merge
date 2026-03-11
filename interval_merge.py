#!/usr/bin/env python3
"""Interval merge — merge overlapping intervals."""
import sys
def merge(intervals):
    intervals.sort()
    merged = [intervals[0]]
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged
def intersection(a, b):
    result = []; i = j = 0
    while i < len(a) and j < len(b):
        lo = max(a[i][0], b[j][0]); hi = min(a[i][1], b[j][1])
        if lo <= hi: result.append((lo, hi))
        if a[i][1] < b[j][1]: i += 1
        else: j += 1
    return result
if __name__ == "__main__":
    intervals = [(1,3),(2,6),(8,10),(15,18),(17,20)]
    print(f"Input:    {intervals}")
    print(f"Merged:   {merge(intervals)}")
    a = [(1,5),(10,15),(20,25)]; b = [(3,8),(12,18)]
    print(f"\nA: {a}")
    print(f"B: {b}")
    print(f"A∩B: {intersection(a, b)}")
