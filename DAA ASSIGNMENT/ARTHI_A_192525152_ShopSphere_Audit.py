import math
import time

# ==========================================================
# ShopSphere Scalability Audit – Verification & Implementation
# Name: ARTHI A | Reg. No.: 192525152 | Course: CSA06
# ==========================================================

# ----------------------------------------------------------
# Module M1: Duplicate-Listing Detector
# ----------------------------------------------------------
def m1_current_duplicate_detector(products):
    """Current O(n^2) nested-loop approach."""
    comparisons = 0
    duplicates = []
    n = len(products)
    for i in range(n - 1):
        for j in range(i + 1, n):
            comparisons += 1
            if (products[i]["title"] == products[j]["title"] and
                products[i]["seller"] == products[j]["seller"]):
                duplicates.append(j)
    return duplicates, comparisons


def m1_redesigned_hash_detector(products):
    """Redesigned O(n) average-time Hash Set approach."""
    seen = set()
    duplicates = []
    for idx, prod in enumerate(products):
        key = (prod["title"], prod["seller"])
        if key in seen:
            duplicates.append(idx)
        else:
            seen.add(key)
    return duplicates


# ----------------------------------------------------------
# Module M2: API Rate Limiter
# ----------------------------------------------------------
def m2_api_rate_limiter_audit_count(n):
    """Counts exact number of Audit(Request[j]) calls."""
    i = 1
    audits = 0
    while i < n:
        for _ in range(i):
            audits += 1  # Audit(Request[j])
        i *= 2
    return audits


# ----------------------------------------------------------
# Module M3: Product Search (S1 Sequential & S2 Binary)
# ----------------------------------------------------------
def m3_sequential_search_s1(arr, target):
    """Version S1: Sequential scan – O(n) worst case, O(1) space."""
    comparisons = 0
    for idx, val in enumerate(arr):
        comparisons += 1
        if val == target:
            return idx, comparisons
    return -1, comparisons


def m3_binary_search_iterative_s2(arr, target):
    """Version S2 (Iterative): O(log n) time, O(1) auxiliary space."""
    low, high = 0, len(arr) - 1
    comparisons = 0
    while low <= high:
        mid = (low + high) // 2
        comparisons += 1
        if arr[mid] == target:
            return mid, comparisons
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, comparisons


def m3_binary_search_recursive_s2(arr, target, low=0, high=None, comparisons=0):
    """Version S2 (Recursive): O(log n) time, O(log n) call stack space."""
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1, comparisons
    mid = (low + high) // 2
    comparisons += 1
    if arr[mid] == target:
        return mid, comparisons
    elif arr[mid] < target:
        return m3_binary_search_recursive_s2(arr, target, mid + 1, high, comparisons)
    else:
        return m3_binary_search_recursive_s2(arr, target, low, mid - 1, comparisons)


# ----------------------------------------------------------
# Module M4 & M5: Recurrence Estimators & Scalability Audit
# ----------------------------------------------------------
def run_scalability_audit(n=1_000_000, ops_per_sec=1e8, window_sec=600):
    print(f"=== ShopSphere Scalability Audit (n = {n:,}) ===")
    print(f"Server speed: {ops_per_sec:.0e} ops/sec | Nightly window: {window_sec} s\n")

    # Part (b): M2 verification at n = 1,024
    print(f"[Verification] M2 Audit() count for n = 1,024: {m2_api_rate_limiter_audit_count(1024)} (Formula 2^10 - 1 = {2**10 - 1})")

    # Part (e): S1 average case at p = 0.5
    p = 0.5
    s1_avg = p * (n + 1) / 2 + (1 - p) * n
    print(f"[Verification] S1 avg comparisons (n={n:,}, p={p}): {s1_avg:,.2f}\n")

    # Part (g): Estimated operations and execution times
    k_m2 = math.ceil(math.log2(n))
    results = [
        ("M1 – Duplicate Detector", n * (n - 1) // 2),
        ("M2 – API Rate Limiter", 2**k_m2 - 1),
        ("S2 – Binary Search", math.floor(math.log2(n)) + 1),
        ("M4 – Current (4T(n/2)+n)", n**2),
        ("M4 – Redesign (2T(n/2)+n)", n * math.log2(n)),
        ("M5 – Sales Analytics", n * (math.log2(n) ** 2)),
    ]

    print(f"{'Module':<28} {'Est. Operations':>20} {'Est. Time (s)':>16} {'Status':>8}")
    print("-" * 76)
    for name, ops in results:
        est_time = ops / ops_per_sec
        status = "PASS" if est_time <= window_sec else "FAIL"
        print(f"{name:<28} {ops:>20,.0f} {est_time:>16.6f} {status:>8}")


if __name__ == "__main__":
    # Small functional test for M1
    sample_products = [
        {"title": "Phone", "seller": "A"},
        {"title": "Laptop", "seller": "B"},
        {"title": "Phone", "seller": "A"},
        {"title": "Watch", "seller": "C"},
    ]
    dups_cur, cmp_cur = m1_current_duplicate_detector(sample_products)
    dups_new = m1_redesigned_hash_detector(sample_products)
    print(f"M1 Sample -> Current dups: {dups_cur} ({cmp_cur} cmps) | Hash dups: {dups_new}")

    # Small functional test for S1 and S2
    catalogue = list(range(100))
    print(f"S1 Search(73) -> index, cmps: {m3_sequential_search_s1(catalogue, 73)}")
    print(f"S2 Iterative(73) -> index, cmps: {m3_binary_search_iterative_s2(catalogue, 73)}")
    print(f"S2 Recursive(73) -> index, cmps: {m3_binary_search_recursive_s2(catalogue, 73)}\n")

    # Run full scalability report for n = 1,000,000
    run_scalability_audit()
