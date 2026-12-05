import time
import platform

def work(n):
    total = 0
    for i in range(n):
        total += i * i
    return total

print("Python", platform.python_version())

for n in [1_000_000, 10_000_000, 50_000_000]:
    times = []
    for run in range(3):
        start = time.perf_counter()
        work(n)
        times.append(time.perf_counter() - start)
    print("\nSize:", n)
    print("Runs (s):", [round(t, 3) for t in times])
    print("Median (s):", round(sorted(times)[1], 3))
