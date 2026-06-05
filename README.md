# Subset Sum Optimization Project

**Author:** Abdallah Al Homsi  
**Email:** homsiabdullah4@gmail.com  
**Phone:** +962 79 58787 27

## Project Overview

This repository contains an algorithmic optimization project focused on the **Subset Sum problem**. The goal is to select a subset of positive integers whose sum is as close as possible to a target value without exceeding it.

The project compares two approaches:

1. **Brute Force Algorithm**
   - Exact method.
   - Checks every possible subset.
   - Always finds the optimal feasible solution.
   - Becomes slow for large input sizes because it has exponential growth.

2. **Greedy Heuristic Algorithm**
   - Fast practical method.
   - Sorts values in descending order.
   - Adds a value only when it does not exceed the target.
   - Always returns a valid feasible subset.
   - Does not always guarantee the optimal solution, so it is compared experimentally against brute force.

## What Is Used

The project uses:

- **Python** for implementation
- **Jupyter Notebook** for analysis and experiments
- **NumPy** for numerical support
- **Pandas** for storing and analyzing testing results
- **Matplotlib** for generating performance and quality visualizations
- **itertools** for generating combinations in the brute-force solution
- **time.perf_counter()** for runtime measurement
- **CSV files** for experiment outputs

## Main Features

- Random Subset Sum instance generator
- Exact brute-force solver
- Greedy heuristic solver
- Initial correctness testing
- Runtime performance testing
- Quality testing against optimal brute-force results
- Functional testing using different input cases
- Visual analysis of runtime and solution quality

## Repository Structure

```text
subset-sum-optimization-project/
│
├── README.md
├── requirements.txt
├── LICENSE
├── .gitignore
│
├── src/
│   └── subset_sum.py
│
├── notebooks/
│   └── subset_sum_optimization_analysis.ipynb
│
├── data/
│   ├── initial_testing_results.csv
│   ├── performance_results.csv
│   ├── quality_results.csv
│   ├── quality_summary.csv
│   └── functional_testing_results.csv
│
└── plots/
    ├── greedy_mean_runtime_vs_input_size.png
    ├── greedy_fitted_runtime_model.png
    ├── greedy_runtime_log_log_plot.png
    ├── greedy_quality_ratio_vs_input_size.png
    └── greedy_optimal_match_rate.png
```

## Algorithm Summary

### Brute Force

The brute-force algorithm checks all possible subsets and keeps the best subset whose sum does not exceed the target. It is useful as a correctness benchmark because it always finds the optimal solution.

- **Time complexity:** `Θ(n · 2^n)`
- **Space complexity:** `O(n)`
- **Guarantee:** Optimal solution

### Greedy Heuristic

The greedy heuristic sorts the input values from largest to smallest, then selects each value if it fits within the remaining target capacity. It is much faster than brute force and works well for large input sizes.

- **Time complexity:** `Θ(n log n)`
- **Space complexity:** `O(n)`
- **Guarantee:** Valid feasible solution, but not always optimal

## Experimental Results

### Runtime Performance

The greedy heuristic was tested on input sizes up to **10,000**. The runtime increased gradually, which supports the expected `Θ(n log n)` behavior.

Example runtime results:

| Input Size | Mean Runtime |
|---:|---:|
| 50 | 0.000011 s |
| 1,600 | 0.000800 s |
| 10,000 | 0.005763 s |

A fitted runtime model was also produced using `n log₂(n)` as the independent variable.

### Solution Quality

The greedy heuristic was compared against brute force on smaller input sizes where the optimal answer could still be computed exactly.

Key observations:

- Mean quality ratio stayed above **0.968** across tested input sizes.
- The best mean quality ratio was about **0.9969**.
- The greedy heuristic was usually very close to the optimal solution.
- All functional tests returned valid feasible subsets.

## Visualizations

The `plots/` folder includes:

- Greedy runtime vs input size
- Log-log runtime growth plot
- Fitted runtime model
- Mean quality ratio vs input size
- Greedy optimal match rate vs input size

## How to Run

Install the required packages:

```bash
pip install -r requirements.txt
```

Open the notebook:

```bash
jupyter notebook notebooks/subset_sum_optimization_analysis.ipynb
```

Or import the algorithms directly:

```python
from src.subset_sum import generate_subset_sum_instance, brute_force_subset_sum, greedy_subset_sum

values, target = generate_subset_sum_instance(n=10, seed=42)

optimal_subset, optimal_sum, exact, runtime = brute_force_subset_sum(values, target)
greedy_subset, greedy_sum, greedy_exact, greedy_runtime = greedy_subset_sum(values, target)
```

## Contact

**Abdallah Al Homsi**  
Email: homsiabdullah4@gmail.com  
Phone: +962 79 58787 27
