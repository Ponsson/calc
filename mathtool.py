import sys
import time
from calc import equation
from calc import stats
from calc import series
from calc import integrate
from calc import arrays
from calc import sorting
from calc import selection
from cli import build_parser

def handle_solve(args):
    if args.a is None and args.b is None and args.c is None:
        try:
            a_s = int(input("Введите A: "))
        except ValueError:
            raise ValueError("заданный коэффициент не является числом")
        equation.check_range('A', a_s)
        try:
            b_s = int(input("Введите B: "))
        except ValueError:
            raise ValueError("заданный коэффициент не является числом")
        equation.check_range('B', b_s)
        try:
            c_s = int(input("Введите C: "))
        except ValueError:
            raise ValueError("заданный коэффициент не является числом")
        equation.check_range('C', c_s)
    elif args.a is not None and args.b is not None and args.c is not None:
        a_s = args.a
        b_s = args.b
        c_s = args.c
    else:
        raise ValueError("введите все 3 коэффициента либо ни одного")
    try:
        a = int(a_s)
        b = int(b_s)    
        c = int(c_s)
    except ValueError:
        raise ValueError("заданный коэффициент не является числом")
    equation.check_coef(a, b, c)


    kind, d, roots = equation.solve(a, b, c)
    if roots is None:
        print(f'Уравнение {kind}\n D = {d}\n Действительных корней нет')
    else:
        if kind == 'квадратное':
            if d == 0:
                print(f'Уравнение {kind}\n D = {d}\n Действительный корень: {roots[0]:.3f}')
            else:
                print(f'Уравнение {kind}\n D = {d}\n Действительные корни: {roots[0]:.3f}, {roots[1]:.3f}')
        else:
            print(f'Уравнение {kind}\n Действительный корень: {roots[0]:.3f}')

def handle_stats(args):
    numbers = []
    if args.input:
        with open(args.input, encoding = 'utf-8-sig') as handle:
            numbers = read_numbers(handle)
    else:
        while True:
            t = input()
            if t != '':
                numbers.extend(read_numbers(t.split()))
            elif t == '':
                break
    
    stats.check_nums(numbers)
    print(f'Количество: {len(numbers)}')
    for lab, func, form in stats.end:
        value = func(numbers)
        if value is None:
            print(f'{lab}: не существует')
        else:
            print(f'{lab}: {value:{form}}')
    return 0


def read_numbers(src):
    numbers = []
    for line in src:
        for wd in line.split():
            try:
                number = float(wd)
            except ValueError:
                raise ValueError(f"значение {wd} не является числом")
            numbers.append(number)
    return numbers

def handle_series(args):
    term, form = series.FRMLS[args.func]

    if args.terms is not None:
        series.check_terms(args.terms)
        res = series.sum_by_term(term, args.terms)
        count = args.terms
    else:
        series.check_eps(args.eps)
        res, count = series.sum_by_eps(term, args.eps)

    print(form)
    print(f'Количество членов ряда: {count}')
    print(f'Сумма ряда: {res:.4f}')
    return 0

def handle_integrate(args):
    func, form, low, high, inclusive = integrate.FUNCS[args.func]

    integrate.check_bounds(args.lower, args.upper, low, high, inclusive)
    integrate.check_steps(args.steps)

    print(form)
    res = integrate.integrate(func, args.lower, args.upper, args.steps)
    print(f'Значение интегралла: {res:.4f}')
    return 0

def read_array(path=None):
    if path:
        with open(path, encoding ="utf-8-sig") as file:
            text = file.read()
    else:
        print('Введите числа', file=sys.stderr)
        lines = []
        while True:
            try:
                line = input()
            except EOFError:
                break
            if not line.strip():
                break
            lines.append(line)
        text = ' '.join(lines)
    text = text.replace(',', ' ')
    words = text.split()
    values = []
    for word in words:
        try:
            value = int(word)
        except ValueError:
            raise ValueError(f"значение {word} не является целым числом")
        values.append(value)
    if len(values) < 1:
        raise ValueError("необходимо ввести хотя бы одно число")
    if len(values) > arrays.MAX_COUNT:
        raise ValueError(f"Количество элементов превышает максимальное")
    for value in values:
        if value < arrays.MIN_VALUE or value > arrays.MAX_VALUE:
            raise ValueError(f"значение {value} выходит за допустимый диапазон [{arrays.MIN_VALUE}, {arrays.MAX_VALUE}]")
    return values 

def write_array(path, values):
    with open(path, 'w', encoding = 'utf-8') as file:
        file.write(" ".join(str(x) for x in values)+ '\n')

def handle_fill(args):
    arrays.valid_fill(args.count, args.min, args.max)
    array = arrays.fill(args.count, args.min, args.max, args.seed)
    if args.output:
        write_array(args.output, array)
        print(f'Записано элементов: {len(array)} в файл {args.output}')
    else:
        print(" ".join(str(x) for x in array))
    return 0

def handle_search(args):
    if abs(args.value) > arrays.MAX_SEARCH:
        raise ValueError('модуль искомого больше максимального значения')
    values = read_array(args.input)
    if not arrays.is_ascending(values):
        raise ValueError('массив не отсортирован по возрастанию')
    index = arrays.binary_search(values, args.value)
    if index is None:
        print(f'Значение {args.value} не найдено')
        return 1
    print(f'Значение {args.value} имеет элемент с индексом {index + 1}')
    return 0

def run_sort(method_name, args):
    array = read_array(args.input)
    method = sorting.METHODS[method_name]
    measure(f'sort({method_name})', method, [array, args.order == 'desc'])
    if args.output:
        write_array(args.output, array)
        part = f'Записано элементов: {len(array)} в файл {args.output}'
    else:
        part = ' '.join(str(x) for x in array)
    print(part + '; Массив отсортирован.')
    return 0

def handle_sort(args):
    return run_sort(args.method, args)

def handle_quick(args):
    return run_sort('quick', args)

def handle_merge(args):
    return run_sort('merge', args)

def handle_heap(args):
    return run_sort('heap', args)

def measure(name, oper, parameters):
    begin = time.perf_counter()
    result = oper(*parameters)
    elapsed = time.perf_counter() - begin
    print(f'Время операции {name}: {elapsed:.6f} с', file=sys.stderr)
    return result    

def handle_select(args):
    array = read_array(args.input)
    result = measure('select', selection.statistic, [array, args.rank, args.seed])
    print(f'Значение порядковой статистики: {result}')
    return 0

def handle_shuffle(args):
    array = read_array(args.input)
    measure('shuffle', arrays.shuffle, [array, args.seed])
    if args.output:
        write_array(args.output, array)
        part = f'Записано элементов {len(array)} в файл {args.output}'
    else:
        part = ' '.join(str(x) for x in array)
    print(part + '; Массив перемешан')
    return 0

def main(argv):
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.command is None:
        parser.print_help()
        return 0
    try:
        if args.command == 'solve':
            return handle_solve(args)
        elif args.command == 'stats':
            return handle_stats(args)
        elif args.command == 'series':
            return handle_series(args)
        elif args.command == 'integrate':
            return handle_integrate(args)
        elif args.command == 'fill':
            return handle_fill(args)
        elif args.command == 'sort':
            return handle_sort(args)
        elif args.command == 'search':  
            return handle_search(args)
        elif args.command == 'quick':  
            return handle_quick(args)
        elif args.command == 'merge':  
            return handle_merge(args)
        elif args.command == 'heap':  
            return handle_heap(args)
        elif args.command == 'select':
            return handle_select(args)
        elif args.command == 'shuffle':
            return handle_shuffle(args)
    except (ValueError, OSError) as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        return 1
if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))