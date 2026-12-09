from calc.sorting import bubble, selection, insertion, counting, quick, merge, heap
import time
from calc.arrays import fill

a = fill(2000)

def ti(m):
    b = a.copy()
    t = time.perf_counter()
    m(b)
    t = time.perf_counter() - t
    print(m, t)

ti(bubble)
ti(selection)
ti(insertion)
ti(counting)
ti(quick)
ti(merge)
ti(heap)
