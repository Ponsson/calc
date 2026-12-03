import random
MIN_VALUE = -100
MAX_VALUE = 100
MAX_COUNT = 1_000_000
MAX_SEARCH = 1000


def fill(count, low = MIN_VALUE, high = MAX_VALUE, seed = None):
    random.seed(seed)
    values = []
    for _ in range(count):
        values.append(random.randint(low, high))
    return values

def valid_fill(count, low, high):
    if count < 1 or count > MAX_COUNT:
        raise ValueError(f"Количество элементов должно быть в диапазоне [1, {MAX_COUNT}]")
    if low > high:
        raise ValueError(f"Нижняя граница {low} не может быть больше верхней границы {high}")
    if low < MIN_VALUE or high > MAX_VALUE:
        raise ValueError(f"Границы должны быть в диапазоне [{MIN_VALUE}, {MAX_VALUE}]")

def is_ascending(values):
    for i in range(0, len(values) - 1):
        if values[i]> values[i+1]:
            return False
    return True

def binary_search(values, target):
    left, right = 0, len(values) - 1
    while left <= right:
        middle = (left + right) // 2
        if values[middle] == target:
            return middle
        elif values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return None