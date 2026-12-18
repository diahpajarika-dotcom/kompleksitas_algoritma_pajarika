import random
import time
import sys

# Menaikkan batas rekursi Python untuk pengujian data besar
sys.setrecursionlimit(20000)

# ==========================================
# 1. DIVIDE AND CONQUER: MERGE SORT
# ==========================================
def merge_sort(arr):
    stats = {"splits": 0}
    
    def _sort(a):
        if len(a) <= 1:
            return a
        stats["splits"] += 1
        mid = len(a) // 2
        left = _sort(a[:mid])
        right = _sort(a[mid:])
        return _merge(left, right)
    
    def _merge(left, right):
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result

    sorted_arr = _sort(arr)
    return sorted_arr, stats["splits"]

# ==========================================
# 2. DIVIDE AND CONQUER: QUICK SORT
# ==========================================
def quick_sort(arr):
    stats = {"splits": 0}
    
    def _sort(a):
        if len(a) <= 1:
            return a
        stats["splits"] += 1
        # Menggunakan elemen tengah sebagai pivot untuk menghindari O(n^2) pada data terurut
        pivot = a[len(a) // 2]
        left = [x for x in a if x < pivot]
        middle = [x for x in a if x == pivot]
        right = [x for x in a if x > pivot]
        return _sort(left) + middle + _sort(right)

    sorted_arr = _sort(arr)
    return sorted_arr, stats["splits"]

# ==========================================
# PENGUJIAN SORTING (DATA ACAK YANG SAMA)
# ==========================================
def main():
    print("=" * 75)
    print("KELOMPOK 2: DIVIDE AND CONQUER (MERGE SORT & QUICK SORT)")
    print("=" * 75)

    print(f"\n{'N':>6} | {'Merge Sort (ms)':>15} | {'Splits':>7} | {'Quick Sort (ms)':>15} | {'Splits':>7} | {'Hasil Sama?':>11}")
    print("-" * 75)
    for size in [10, 100, 1000, 10000]:
        data = [random.randint(1, 100000) for _ in range(size)]
        
        t0 = time.perf_counter()
        res_m, split_m = merge_sort(data.copy())
        t_merge = (time.perf_counter() - t0) * 1000
        
        t0 = time.perf_counter()
        res_q, split_q = quick_sort(data.copy())
        t_quick = (time.perf_counter() - t0) * 1000
        
        sama = "Ya" if res_m == res_q else "Tidak"
        print(f"{size:6d} | {t_merge:15.3f} | {split_m:7d} | {t_quick:15.3f} | {split_q:7d} | {sama:>11}")

    print("\n=== CONTOH HASIL PENGURUTAN DATA KECIL ===")
    contoh = [38, 27, 43, 3, 9, 82, 10]
    m_res, m_sp = merge_sort(contoh.copy())
    q_res, q_sp = quick_sort(contoh.copy())
    print(f"Input awal : {contoh}")
    print(f"Merge Sort : {m_res} (splits: {m_sp})")
    print(f"Quick Sort : {q_res} (splits: {q_sp})")

if __name__ == "__main__":
    main()