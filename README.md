# Time-Space-Complexities-of-Sorting-Algorithms
# Time and Space Complexities of Sorting Algorithms

## Overview

This project explores the time and space complexities of different sorting algorithms through Python implementations and experimental performance analysis.

The objective is to understand how different sorting techniques perform under varying input sizes and how their theoretical complexities compare with their actual execution times.

The project combines algorithm implementation, complexity analysis, and empirical benchmarking to evaluate the efficiency of different sorting approaches.

## Sorting Algorithms Implemented

The following sorting algorithms are implemented:

1. **Bubble Sort** – Repeatedly compares adjacent elements and swaps them when they are in the wrong order.
2. **Selection Sort** – Finds the minimum element from the unsorted portion and places it in its correct position.
3. **Insertion Sort** – Builds a sorted portion of the array by inserting each element into its appropriate position.
4. **Merge Sort** – Uses the divide-and-conquer approach to divide the array into smaller parts and merge them in sorted order.
5. **Quick Sort** – Uses a pivot element to partition the array into smaller and larger elements.
6. **Heap Sort** – Uses a binary heap data structure to repeatedly extract the maximum element.

## Complexity Analysis

| Algorithm | Best Case | Average Case | Worst Case | Auxiliary Space |
|---|---|---|---|---|
| Bubble Sort | O(n) | O(n²) | O(n²) | O(1) |
| Selection Sort | O(n²) | O(n²) | O(n²) | O(1) |
| Insertion Sort | O(n) | O(n²) | O(n²) | O(1) |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) |
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) average |
| Heap Sort | O(n log n) | O(n log n) | O(n log n) | O(1) |

## Project Objectives

- Implement different sorting algorithms from scratch using Python.
- Understand the theoretical time and space complexities of each algorithm.
- Compare algorithm performance using different input sizes.
- Measure execution time through experimental benchmarking.
- Analyze the relationship between input size and computational efficiency.
- Identify the advantages and limitations of different sorting techniques.

## Technologies Used

- Python 3
- Random
- Time
- Mathematical complexity analysis

## Project Structure

```text
time-space-complexities-of-sorting-algorithms/
│
├── README.md
├── sorting_algorithms.py
├── benchmark.py
└── requirements.txt
```

## How to Run

**1. Clone the repository**

```bash
git clone https://github.com/YOUR-USERNAME/time-space-complexities-of-sorting-algorithms.git
```

**2. Navigate to the project directory**

```bash
cd time-space-complexities-of-sorting-algorithms
```

**3. Run the sorting algorithms**

```bash
python sorting_algorithms.py
```

**4. Run the performance benchmarks**

```bash
python benchmark.py
```

## Experimental Analysis

The benchmarking script generates random datasets of different sizes and measures the execution time of each sorting algorithm.

The results help demonstrate how algorithmic complexity affects performance as the input size increases.

## Key Learning Outcomes

- Understanding Big-O notation and algorithmic efficiency.
- Applying divide-and-conquer techniques.
- Understanding in-place and auxiliary-space requirements.
- Comparing theoretical complexity with experimental performance.
- Developing practical algorithm analysis skills.

## Conclusion

This project demonstrates the importance of selecting appropriate sorting algorithms based on input size, computational requirements, and memory constraints.

It highlights how algorithms with different theoretical complexities behave in practice and provides a foundation for understanding algorithm design and optimization.

---

**Language:** Python  
**Project:** Time and Space Complexities of Sorting Algorithms
