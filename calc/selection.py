import random
from typing import List, Optional


def partition(arr: List[int], left: int, right: int, rng: random.Random) -> int:
    q = rng.randint(left, right)
    arr[q], arr[right] = arr[right], arr[q]
    pivot = arr[right]
    i = left
    for j in range(left, right):
        if arr[j] <= pivot:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
    arr[i], arr[right] = arr[right], arr[i]
    return i


def statistic(values: List[int], k: int, seed: Optional[int] = None) -> int:
    if not isinstance(k, int) or isinstance(k, bool):
        raise ValueError("k должно быть целым числом")
    if len(values) == 0:
        raise ValueError("Список не может быть пустым")
    if k < 1 or k > len(values):
        raise ValueError(f"k ({k}) вне диапазона [1, {len(values)}]")
    rng = random.Random(seed)
    target = k - 1
    left = 0
    right = len(values) - 1
    while left < right:
        p = partition(values, left, right, rng)
        if target == p:
            return values[p]
        elif target < p:
            right = p - 1
        else:
            left = p + 1
    return values[left]