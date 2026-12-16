import random
import time

from sorting_algorithms import (
    bubble_sort,
    selection_sort,
    insertion_sort,
    merge_sort,
    quick_sort,
    heap_sort
)

algorithms = {
    "Bubble Sort": bubble_sort,
    "Selection Sort": selection_sort,
    "Insertion Sort": insertion_sort,
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort,
    "Heap Sort": heap_sort
}

# Different input sizes
input_sizes = [100, 500, 1000, 2000]

print("SORTING ALGORITHM PERFORMANCE COMPARISON")
print("-" * 65)

for size in input_sizes:

    # Generate random dataset
    numbers = [random.randint(1, 10000) for i in range(size)]

    print("\nInput Size:", size)
    print("-" * 65)

    for name, algorithm in algorithms.items():

        data = numbers.copy()

        start_time = time.perf_counter()

        result = algorithm(data)

        end_time = time.perf_counter()

        execution_time = end_time - start_time

        # Check whether the output is correctly sorted
        if result == sorted(numbers):
            print(name, ":", round(execution_time, 6), "seconds")
        else:
            print(name, ": Incorrect Output")
