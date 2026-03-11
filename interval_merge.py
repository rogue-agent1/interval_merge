#!/usr/bin/env python3
"""Interval operations — merge, intersect, complement, union, gaps.

Operates on lists of [start, end) intervals.

Usage:
    python interval_merge.py merge "[1,3] [2,5] [7,9]"
    python interval_merge.py --test
"""

import sys


def merge(intervals: list) -> list:
    """Merge overlapping intervals."""
    if not intervals:
        return []
    sorted_iv = sorted(intervals, key=lambda x: x[0])
    merged = [list(sorted_iv[0])]
    for start, end in sorted_iv[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


def intersect(a: list, b: list) -> list:
    """Intersection of two interval lists."""
    result = []
    i = j = 0
    a, b = merge(a), merge(b)
    while i < len(a) and j < len(b):
        lo = max(a[i][0], b[j][0])
        hi = min(a[i][1], b[j][1])
        if lo < hi:
            result.append([lo, hi])
        if a[i][1] < b[j][1]:
            i += 1
        else:
            j += 1
    return result


def union(a: list, b: list) -> list:
    """Union of two interval lists."""
    return merge(a + b)


def subtract(a: list, b: list) -> list:
    """Subtract b from a (a - b)."""
    result = []
    a = merge(a)
    b = merge(b)
    bi = 0
    for start, end in a:
        cur = start
        while bi < len(b) and b[bi][0] < end:
            if b[bi][1] <= cur:
                bi += 1
                continue
            if b[bi][0] > cur:
                result.append([cur, min(b[bi][0], end)])
            cur = max(cur, b[bi][1])
            if b[bi][1] >= end:
                break
            bi += 1
        if cur < end:
            result.append([cur, end])
    return result


def gaps(intervals: list) -> list:
    """Find gaps between intervals."""
    m = merge(intervals)
    result = []
    for i in range(1, len(m)):
        if m[i][0] > m[i-1][1]:
            result.append([m[i-1][1], m[i][0]])
    return result


def complement(intervals: list, lo: float = float('-inf'), hi: float = float('inf')) -> list:
    """Complement within [lo, hi)."""
    m = merge(intervals)
    result = []
    cur = lo
    for start, end in m:
        if start > cur:
            result.append([cur, start])
        cur = max(cur, end)
    if cur < hi:
        result.append([cur, hi])
    return result


def total_length(intervals: list) -> float:
    """Total covered length."""
    return sum(end - start for start, end in merge(intervals))


def contains(intervals: list, point: float) -> bool:
    """Check if point is covered by any interval."""
    for start, end in intervals:
        if start <= point < end:
            return True
    return False


def test():
    print("=== Interval Operations Tests ===\n")

    # Merge
    assert merge([[1,3],[2,5],[7,9]]) == [[1,5],[7,9]]
    assert merge([[1,10],[2,3],[4,5]]) == [[1,10]]
    assert merge([]) == []
    print("✓ Merge")

    # Intersect
    assert intersect([[1,5],[7,10]], [[3,8]]) == [[3,5],[7,8]]
    assert intersect([[1,2]], [[3,4]]) == []
    print("✓ Intersect")

    # Union
    assert union([[1,3]], [[2,5]]) == [[1,5]]
    assert union([[1,2]], [[3,4]]) == [[1,2],[3,4]]
    print("✓ Union")

    # Subtract
    assert subtract([[1,10]], [[3,5],[7,8]]) == [[1,3],[5,7],[8,10]]
    assert subtract([[1,5]], [[1,5]]) == []
    assert subtract([[1,5]], [[6,7]]) == [[1,5]]
    print("✓ Subtract")

    # Gaps
    assert gaps([[1,3],[5,7],[10,12]]) == [[3,5],[7,10]]
    assert gaps([[1,5],[3,7]]) == []
    print("✓ Gaps")

    # Complement
    assert complement([[2,5],[8,10]], lo=0, hi=15) == [[0,2],[5,8],[10,15]]
    print("✓ Complement")

    # Total length
    assert total_length([[1,3],[2,5],[7,9]]) == 6  # [1,5]+[7,9] = 4+2
    print("✓ Total length")

    # Contains
    assert contains([[1,5],[7,10]], 3)
    assert not contains([[1,5],[7,10]], 6)
    print("✓ Contains")

    print("\nAll tests passed! ✓")


if __name__ == "__main__":
    if not sys.argv[1:] or sys.argv[1] == "--test":
        test()
