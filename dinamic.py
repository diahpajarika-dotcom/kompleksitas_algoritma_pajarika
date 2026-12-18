import time
import sys

# Menaikkan batas rekursi Python jika diperlukan
sys.setrecursionlimit(20000)

# ==========================================
# FIBONACCI: REKURSI, MEMOIZATION, TABULATION
# ==========================================
def fib_recursive(n, counter):
    counter["calls"] += 1
    if n <= 1:
        return n
    return fib_recursive(n - 1, counter) + fib_recursive(n - 2, counter)

def fib_memo(n, memo=None, counter=None):
    if memo is None:
        memo = {}
    if counter is None:
        counter = {"calls": 0}
    counter["calls"] += 1
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fib_memo(n - 1, memo, counter) + fib_memo(n - 2, memo, counter)
    return memo[n]

def fib_tabulation(n):
    if n <= 1:
        return n, 1
    dp = [0] * (n + 1)
    dp[1] = 1
    iterations = 0
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
        iterations += 1
    return dp[n], iterations

# ==========================================
# PENGUJIAN FIBONACCI (INPUT n YANG SAMA)
# ==========================================
def main():
    print("=" * 85)
    print("KELOMPOK 2: DYNAMIC PROGRAMMING (FIBONACCI)")
    print("=" * 85)

    print(f"\n{'n':>3} | {'Hasil F(n)':>10} | {'Rekursi (ms / calls)':>24} | {'Memo (ms / calls)':>20} | {'Tab (ms / iter)':>18}")
    print("-" * 85)
    for n in [10, 20, 30, 35]:
        c_rec = {"calls": 0}
        t0 = time.perf_counter()
        val_rec = fib_recursive(n, c_rec)
        t_rec = (time.perf_counter() - t0) * 1000
        
        c_mem = {"calls": 0}
        t0 = time.perf_counter()
        val_mem = fib_memo(n, None, c_mem)
        t_mem = (time.perf_counter() - t0) * 1000
        
        t0 = time.perf_counter()
        val_tab, it_tab = fib_tabulation(n)
        t_tab = (time.perf_counter() - t0) * 1000
        
        print(f"{n:3d} | {val_rec:10d} | {t_rec:8.3f} / {c_rec['calls']:13d} | {t_mem:6.3f} / {c_mem['calls']:11d} | {t_tab:6.3f} / {it_tab:9d}")

if __name__ == "__main__":
    main()