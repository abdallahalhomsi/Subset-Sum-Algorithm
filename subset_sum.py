"""Subset Sum algorithms and testing utilities."""

from __future__ import annotations

import itertools
import math
import random
import time
from typing import Iterable, Optional


def generate_subset_sum_instance(
    n: int,
    min_value: int = 1,
    max_value: int = 100,
    target_ratio: float = 0.5,
    seed: Optional[int] = None,
) -> tuple[list[int], int]:
    """Generate a random Subset Sum instance.

    Args:
        n: Number of values in the input list.
        min_value: Smallest generated positive integer.
        max_value: Largest generated positive integer.
        target_ratio: Fraction of the total sum used as the target.
        seed: Optional random seed for reproducibility.

    Returns:
        A tuple containing the generated list and target value.
    """
    if seed is not None:
        random.seed(seed)

    if n <= 0:
        raise ValueError("n must be greater than 0.")
    if min_value <= 0:
        raise ValueError("min_value must be positive.")
    if max_value < min_value:
        raise ValueError("max_value must be greater than or equal to min_value.")
    if not (0 < target_ratio <= 1):
        raise ValueError("target_ratio must be between 0 and 1.")

    values = [random.randint(min_value, max_value) for _ in range(n)]
    target = math.floor(sum(values) * target_ratio)
    return values, target


def brute_force_subset_sum(values: Iterable[int], target: int) -> tuple[list[int], int, bool, float]:
    """Find the optimal feasible subset sum using exhaustive search.

    The returned subset has the largest possible sum less than or equal to the target.
    This algorithm is exact, but exponential in the number of values.
    """
    values = list(values)
    start_time = time.perf_counter()

    best_subset: list[int] = []
    best_sum = 0

    for subset_size in range(len(values) + 1):
        for subset in itertools.combinations(values, subset_size):
            current_sum = sum(subset)
            if current_sum <= target and current_sum > best_sum:
                best_subset = list(subset)
                best_sum = current_sum
            if best_sum == target:
                return best_subset, best_sum, True, time.perf_counter() - start_time

    return best_subset, best_sum, best_sum == target, time.perf_counter() - start_time


def greedy_subset_sum(values: Iterable[int], target: int) -> tuple[list[int], int, bool, float]:
    """Approximate Subset Sum using a descending-order greedy heuristic.

    The algorithm sorts values from largest to smallest and adds each value when it does not
    exceed the target. It is fast and always feasible, but not always optimal.
    """
    start_time = time.perf_counter()
    selected_subset: list[int] = []
    current_sum = 0

    for value in sorted(values, reverse=True):
        if current_sum + value <= target:
            selected_subset.append(value)
            current_sum += value

    return selected_subset, current_sum, current_sum == target, time.perf_counter() - start_time
