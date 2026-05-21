import random, time
from BubbleSort import BubbleSort
from quicksort import quicksort
from prettytable import PrettyTable

large_best = list(range(1000))
large_avg = random.sample(range(1000), 1000)
large_worst = list(range(999, -1, -1))
small_best = [1, 3, 5, 7, 9]
small_avg = [3, 1, 7, 2, 9]
small_worst = [9, 7, 5, 3, 1]

arrarr = [large_best,
large_avg,
large_worst,
small_best,
small_avg,
small_worst]

def benchmark_sort(sort_func, data, label):
    start = time.perf_counter()
    result = sort_func(data.copy())  
    end = time.perf_counter()
    print(f"{label}: {result}")
    return (end - start)

# Тестирование BubbleSort
print("=== BubbleSort Results ===")
a = benchmark_sort(BubbleSort, large_best, "BubbleSort large_best")
a1 = benchmark_sort(BubbleSort, large_avg, "BubbleSort large_avg")
a2 = benchmark_sort(BubbleSort, large_worst, "BubbleSort large_worst")
a3 = benchmark_sort(BubbleSort, small_best, "BubbleSort small_best")
a4 = benchmark_sort(BubbleSort, small_avg, "BubbleSort small_avg")
a5 = benchmark_sort(BubbleSort, small_worst, "BubbleSort small_worst")

# Тестирование QuickSort
print("\n=== QuickSort Results ===")
b = benchmark_sort(quicksort, large_best, "QuickSort large_best")
b1 = benchmark_sort(quicksort, large_avg, "QuickSort large_avg")
b2 = benchmark_sort(quicksort, large_worst, "QuickSort large_worst")
b3 = benchmark_sort(quicksort, small_best, "QuickSort small_best")
b4 = benchmark_sort(quicksort, small_avg, "QuickSort small_avg")
b5 = benchmark_sort(quicksort, small_worst, "QuickSort small_worst")

table = PrettyTable()
table.field_names = ["Название", "BubbleSort", "QuickSort"]
table.add_row(["large_best", a, b])
table.add_row(["large_avg", a1, b1])
table.add_row(["large_worst", a2, b2])
table.add_row(["small_best", a3, b3])
table.add_row(["small_avg", a4, b4])
table.add_row(["small_worst", a5, a5])

print(table)

print("""Отчёт о Анализ двух сортировок 
Автор: Калачев Николай Игоревич
Сорировки: Пузырьковая и Быстрая
Таблицо: есть
Итог: быстрая сортировка быстрее пузырьковой сортировки""")