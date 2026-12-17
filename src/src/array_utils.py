"""Модуль алгоритмов обработки одномерных массивов и симуляции Доски Гальтона."""

import random
from typing import List, Dict, Tuple


def get_sum_and_mean(data: List[float]) -> Tuple[float, float]:
    """Вычисляет сумму элементов массива и среднее арифметическое."""
    total = sum(data)
    mean = total / len(data) if data else 0.0
    return total, mean


def find_min_max(data: List[int]) -> Tuple[int, int, int, int]:
    """Возвращает (min_val, min_idx, max_val, max_idx) без использования min() и max()."""
    if not data:
        raise ValueError("Массив не должен быть пустым.")
    min_val = max_val = data[0]
    min_idx = max_idx = 0
    for i in range(1, len(data)):
        if data[i] < min_val:
            min_val, min_idx = data[i], i
        if data[i] > max_val:
            max_val, max_idx = data[i], i
    return min_val, min_idx, max_val, max_idx


def count_by_sign(data: List[int]) -> Dict[str, int]:
    """Подсчитывает количество положительных, отрицательных и нулевых элементов."""
    counts = {"positive": 0, "negative": 0, "zero": 0}
    for x in data:
        if x > 0:
            counts["positive"] += 1
        elif x < 0:
            counts["negative"] += 1
        else:
            counts["zero"] += 1
    return counts


def filter_even(data: List[int]) -> List[int]:
    """Возвращает новый список, содержащий только чётные элементы."""
    return [x for x in data if x % 2 == 0]


def linear_search(data: List[int], target: int) -> int:
    """Выполняет линейный поиск элемента. Возвращает индекс или -1."""
    for i, val in enumerate(data):
        if val == target:
            return i
    return -1


def binary_search(sorted_data: List[int], target: int) -> int:
    """Выполняет бинарный поиск в отсортированном по возрастанию массиве."""
    left, right = 0, len(sorted_data) - 1
    while left <= right:
        mid = (left + right) // 2
        if sorted_data[mid] == target:
            return mid
        elif sorted_data[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def bubble_sort(data: List[int]) -> List[int]:
    """Сортирует копию массива по возрастанию методом пузырька."""
    a = data.copy()
    n = len(a)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
    return a


def drop_ball(rows: int, p_right: float = 0.5) -> int:
    """Симулирует падение одного шарика на Доске Гальтона через заданное число рядов."""
    return sum(1 for _ in range(rows) if random.random() < p_right)
