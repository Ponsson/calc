from calc.arrays import MIN_VALUE, MAX_VALUE


def out_of_order(a, b, descending):
    if descending:
        return a < b
    else:
        return a > b

def bubble(values, descending=False):
    n = len(values)
    for i in range(0, n - 1):
        swapped = False
        for j in range(0, n - 1 - i):
            if out_of_order(values[j], values[j + 1], descending):
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True
        if swapped == False:
            break

def selection(values, descending=False):
    n = len(values)
    for i in range(0, n - 1):
        best = i
        for j in range(i + 1, n):
            if out_of_order(values[best], values[j], descending):
                best = j
        values[i], values[best] = values[best], values[i]

def insertion(values, descending=False):
    n = len(values)
    for i in range(1, n):
        current = values[i]
        j = i
        while j > 0 and out_of_order(values[j - 1], current, descending):
            values[j] = values[j - 1]
            j = j - 1
        values[j] = current

def counting(values, descending=False):
    counts = [0] * (MAX_VALUE - MIN_VALUE + 1)
    for value in values:
        counts[value - MIN_VALUE] += 1
    if descending:
        numbers = reversed(range(len(counts)))
    else:
        numbers = range(len(counts))
    k = 0
    for number in numbers:
        for _ in range(counts[number]):
            values[k] = number + MIN_VALUE
            k += 1

def before(a, b, descending):
    """a должно стоять раньше b в результате (строгое сравнение)"""
    return out_of_order(b, a, descending)

def _quick_sort(values, left, right, descending):
    """Быстрая сортировка Хоара части values[left..right] (границы включены)"""
    while left < right:
        pivot = values[(left + right) // 2]
        i = left
        j = right
        while i <= j:
            while before(values[i], pivot, descending):
                i += 1
            while before(pivot, values[j], descending):
                j -= 1
            if i <= j:
                values[i], values[j] = values[j], values[i]
                i += 1
                j -= 1
        if j - left < right - i:
            _quick_sort(values, left, j, descending)
            left = i
        else:
            _quick_sort(values, i, right, descending)
            right = j

def quick(values, descending=False):
    """Быстрая сортировка: изменяет список, возвращает None"""
    _quick_sort(values, 0, len(values) - 1, descending)

def _merge(values, left, middle, right, descending):
    """Сливает отсортированные values[left..middle] и values[middle+1..right]"""
    result = []
    i = left
    j = middle + 1
    while i <= middle and j <= right:
        if before(values[j], values[i], descending):
            result.append(values[j])
            j += 1
        else:
            result.append(values[i])
            i += 1
    while i <= middle:
        result.append(values[i])
        i += 1
    while j <= right:
        result.append(values[j])
        j += 1
    values[left:right + 1] = result

def _merge(values, left, middle, right, descending):
    """Сливает отсортированные values[left..middle] и values[middle+1..right]"""
    result = []
    i = left
    j = middle + 1
    while i <= middle and j <= right:
        if before(values[j], values[i], descending):
            result.append(values[j])
            j += 1
        else:
            result.append(values[i])
            i += 1
    while i <= middle:
        result.append(values[i])
        i += 1
    while j <= right:
        result.append(values[j])
        j += 1
    values[left:right + 1] = result

def _merge_sort(values, left, right, descending):
    if left >= right:
        return
    middle = (left + right) // 2
    _merge_sort(values, left, middle, descending)
    _merge_sort(values, middle + 1, right, descending)
    _merge(values, left, middle, right, descending)

def merge(values, descending=False):
    """Сортировка слиянием: изменяет список, возвращает None"""
    _merge_sort(values, 0, len(values) - 1, descending)

def _sift(values, i, size, descending):
    """Просеивание элемента i вниз по куче из первых size элементов"""
    while True:
        chosen = i
        for c in (2 * i + 1, 2 * i + 2):
            if c < size:
                if before(values[chosen], values[c], descending):
                    chosen = c
        if chosen == i:
            return
        values[i], values[chosen] = values[chosen], values[i]
        i = chosen

def heap(values, descending=False):
    """Пирамидальная сортировка: изменяет список, возвращает None"""
    n = len(values)
    for i in range(n // 2 - 1, -1, -1):
        _sift(values, i, n, descending)
    for end in range(n - 1, 0, -1):
        values[0], values[end] = values[end], values[0]
        _sift(values, 0, end, descending)

METHODS = {
    'bubble': bubble,
    'selection': selection,
    'insertion': insertion,
    'counting': counting,
    'quick': quick,    
    'merge': merge,    
    'heap': heap 
}