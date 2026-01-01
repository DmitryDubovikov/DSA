# Kth Largest Element in an Array
# https://leetcode.com/problems/kth-largest-element-in-an-array/
# Частота на интервью: ★★★ (очень часто — классика, любят в FAANG)
#
# Задача: найти k-й по величине элемент в неотсортированном массиве.
#
# Пример:
#   Input: nums = [3,2,1,5,6,4], k = 2
#   Output: 5  (отсортированный массив: [6,5,4,3,2,1], 2-й элемент = 5)
#
# ============================================================================
# ПОДХОДЫ К РЕШЕНИЮ
# ============================================================================
#
# 1. Сортировка: O(n log n) — просто, но не оптимально
# 2. Min-Heap размера k: O(n log k) — хороший баланс
# 3. QuickSelect: O(n) в среднем — оптимально, но O(n²) в худшем случае
# 4. Max-Heap: O(n + k log n) — хуже, чем min-heap для малых k
#
# На интервью часто просят все три подхода и их trade-offs!
#
# ============================================================================
# ИНТУИЦИЯ: ПОЧЕМУ MIN-HEAP РАЗМЕРА K?
# ============================================================================
#
# k-й по величине = элемент, который БОЛЬШЕ всех остальных n-k элементов.
#
# Если поддерживать min-heap размера k:
# - В heap всегда k НАИБОЛЬШИХ элементов, виденных до сих пор
# - Корень heap (минимум) — это k-й по величине среди них
# - Меньшие элементы автоматически "выталкиваются"
#
# Пример: nums = [3,2,1,5,6,4], k = 2
#   Добавляем 3: heap = [3]
#   Добавляем 2: heap = [2, 3]  (размер = k = 2)
#   Добавляем 1: 1 < min(heap) = 2, пропускаем
#   Добавляем 5: 5 > 2, заменяем: heap = [3, 5]
#   Добавляем 6: 6 > 3, заменяем: heap = [5, 6]
#   Добавляем 4: 4 < 5, пропускаем
#   Ответ: min(heap) = 5 ✓
#
# ============================================================================

import heapq
import random
from typing import List


def find_kth_largest_sort(nums: List[int], k: int) -> int:
    """
    Решение через сортировку — простое, но не оптимальное.

    Время: O(n log n) — сортировка доминирует
    Память: O(1) или O(n) в зависимости от алгоритма сортировки

    Когда использовать: когда нужен простой код и n небольшое.
    """
    nums.sort(reverse=True)  # Сортируем по убыванию
    return nums[k - 1]  # k-й элемент (1-indexed)


def find_kth_largest_heap(nums: List[int], k: int) -> int:
    """
    Решение через Min-Heap размера k.

    Алгоритм:
    1. Строим min-heap из первых k элементов
    2. Для каждого оставшегося элемента:
       - Если он больше корня (минимума) — заменяем корень
    3. Корень heap = k-й по величине элемент

    Время: O(n log k)
           - Начальное построение heap: O(k)
           - Для оставшихся n-k элементов: O((n-k) log k)
           - Итого: O(n log k)

    Память: O(k) — размер heap

    Почему это лучше O(n log n)?
    - При k = 3, n = 1_000_000: O(n log 3) ≈ O(1.6n) vs O(n log n) ≈ O(20n)
    - Разница в ~12 раз!
    """
    # Строим min-heap из первых k элементов
    heap = nums[:k]
    heapq.heapify(heap)  # O(k)

    # Обрабатываем оставшиеся элементы
    for num in nums[k:]:
        if num > heap[0]:  # Новый элемент больше минимума в heap
            heapq.heapreplace(heap, num)  # O(log k): pop + push за одну операцию

    # Корень heap — k-й по величине элемент
    return heap[0]


def find_kth_largest_quickselect(nums: List[int], k: int) -> int:
    """
    Решение через QuickSelect — O(n) в среднем.

    QuickSelect — это модификация QuickSort для поиска k-го элемента.
    Идея: после разбиения (partition) мы знаем точную позицию pivot.
    Если pivot в позиции k — нашли! Иначе ищем только в нужной половине.

    Алгоритм:
    1. Выбираем случайный pivot
    2. Разбиваем массив: [меньше pivot] [pivot] [больше pivot]
    3. Если позиция pivot = k-1 — нашли ответ
    4. Если позиция > k-1 — ищем в левой части
    5. Если позиция < k-1 — ищем в правой части

    Время: O(n) в среднем, O(n²) в худшем случае
           - Среднее: n + n/2 + n/4 + ... = 2n = O(n)
           - Худшее (плохой pivot каждый раз): n + (n-1) + (n-2) + ... = O(n²)

    Память: O(1) — in-place, только переменные (итеративная версия)
            O(log n) — для рекурсивной версии (стек вызовов)

    Это ОПТИМАЛЬНЫЙ алгоритм для данной задачи!
    Рандомизация pivot делает худший случай крайне маловероятным.
    """
    # Преобразуем k-й по величине в индекс в отсортированном массиве
    # k-й по величине = (n-k)-й по возрастанию (0-indexed)
    k = len(nums) - k

    def partition(left: int, right: int) -> int:
        """
        Разбиение Lomuto: выбираем pivot, переставляем элементы.
        Возвращает финальную позицию pivot.

        После разбиения:
        - Все элементы слева от pivot меньше или равны ему
        - Все элементы справа от pivot больше него
        """
        # Случайный pivot — защита от worst case
        pivot_idx = random.randint(left, right)
        nums[pivot_idx], nums[right] = nums[right], nums[pivot_idx]

        pivot = nums[right]
        store_idx = left  # Сюда будем класть элементы < pivot

        for i in range(left, right):
            if nums[i] < pivot:
                nums[i], nums[store_idx] = nums[store_idx], nums[i]
                store_idx += 1

        # Ставим pivot на своё место
        nums[store_idx], nums[right] = nums[right], nums[store_idx]
        return store_idx

    left, right = 0, len(nums) - 1

    while left <= right:
        pivot_pos = partition(left, right)

        if pivot_pos == k:
            return nums[k]  # Нашли!
        elif pivot_pos < k:
            left = pivot_pos + 1  # Ищем в правой части
        else:
            right = pivot_pos - 1  # Ищем в левой части

    return -1  # Не должны сюда попасть


def find_kth_largest_heapq_nlargest(nums: List[int], k: int) -> int:
    """
    Однострочное решение через heapq.nlargest.

    heapq.nlargest использует heap внутри и даёт O(n log k).
    Это "питонический" способ, но на интервью просят свою реализацию.

    Время: O(n log k)
    Память: O(k)
    """
    return heapq.nlargest(k, nums)[-1]


# ============================================================================
# СРАВНЕНИЕ ПОДХОДОВ
# ============================================================================
#
# Подход         | Время (среднее) | Время (худшее) | Память | Примечания
# ---------------|-----------------|----------------|--------|------------------
# Сортировка     | O(n log n)      | O(n log n)     | O(1)*  | Простой, стабильный
# Min-Heap       | O(n log k)      | O(n log k)     | O(k)   | Хорош для малых k
# QuickSelect    | O(n)            | O(n²)          | O(1)   | Оптимален, но модифицирует массив
# heapq.nlargest | O(n log k)      | O(n log k)     | O(k)   | Питонический способ
#
# * Память O(1) для in-place сортировки, O(n) для Timsort в Python
#
# ============================================================================
# КОГДА ЧТО ИСПОЛЬЗОВАТЬ
# ============================================================================
#
# - k очень маленькое (k << n): Min-Heap — O(n log k) ≈ O(n)
# - k близко к n/2: QuickSelect — O(n) в среднем
# - k близко к n: Min-Heap или QuickSelect
# - Нужна стабильность/простота: Сортировка
# - Нельзя модифицировать массив: Min-Heap (QuickSelect требует модификации)
#
# ============================================================================


# ============================================================================
# ВАРИАЦИЯ: KTH LARGEST ELEMENT IN A STREAM (LeetCode 703)
# ============================================================================

class KthLargest:
    """
    Kth Largest Element in a Stream (LeetCode 703)
    Частота: ★★★

    Проектируем класс для поиска k-го по величине элемента в потоке.
    После каждого добавления элемента нужно вернуть k-й по величине.

    Идея: поддерживаем min-heap размера k.
    - Корень heap всегда = k-й по величине элемент
    - При добавлении: если новый элемент > корня, обновляем heap

    Время:
    - __init__: O(n log k) — построение heap из начальных элементов
    - add: O(log k) — одна операция с heap

    Память: O(k) — храним только k элементов

    Применение: системы рекомендаций, топ-k в реальном времени
    """

    def __init__(self, k: int, nums: List[int]):
        """
        Инициализация с k и начальным массивом.

        Создаём min-heap размера k из nums.
        """
        self.k = k
        self.heap = []

        # Добавляем элементы один за одним, поддерживая размер k
        for num in nums:
            self.add(num)

    def add(self, val: int) -> int:
        """
        Добавляет элемент в поток и возвращает k-й по величине.

        Логика:
        1. Если heap ещё не полон — просто добавляем
        2. Если val > min(heap) — заменяем минимум
        3. Возвращаем корень heap (k-й по величине)
        """
        if len(self.heap) < self.k:
            heapq.heappush(self.heap, val)
        elif val > self.heap[0]:
            heapq.heapreplace(self.heap, val)

        return self.heap[0]


# ============================================================================
# ТЕСТЫ
# ============================================================================

if __name__ == "__main__":
    # Тест 1: базовый случай
    nums1 = [3, 2, 1, 5, 6, 4]
    k1 = 2
    assert find_kth_largest_sort(nums1.copy(), k1) == 5, "Sort test failed"
    assert find_kth_largest_heap(nums1.copy(), k1) == 5, "Heap test failed"
    assert find_kth_largest_quickselect(nums1.copy(), k1) == 5, "QuickSelect test failed"
    assert find_kth_largest_heapq_nlargest(nums1.copy(), k1) == 5, "nlargest test failed"

    # Тест 2: с дубликатами
    nums2 = [3, 2, 3, 1, 2, 4, 5, 5, 6]
    k2 = 4
    assert find_kth_largest_sort(nums2.copy(), k2) == 4, "Sort with duplicates failed"
    assert find_kth_largest_heap(nums2.copy(), k2) == 4, "Heap with duplicates failed"
    assert find_kth_largest_quickselect(nums2.copy(), k2) == 4, "QuickSelect with duplicates failed"

    # Тест 3: k = 1 (максимум)
    nums3 = [7, 6, 5, 4, 3, 2, 1]
    assert find_kth_largest_heap(nums3.copy(), 1) == 7, "k=1 test failed"

    # Тест 4: k = n (минимум)
    assert find_kth_largest_heap(nums3.copy(), 7) == 1, "k=n test failed"

    # Тест 5: KthLargest stream
    kth_largest = KthLargest(3, [4, 5, 8, 2])
    assert kth_largest.add(3) == 4, "Stream add(3) failed"  # [4,5,8], 3 не входит
    assert kth_largest.add(5) == 5, "Stream add(5) failed"  # [5,5,8]
    assert kth_largest.add(10) == 5, "Stream add(10) failed"  # [5,8,10]
    assert kth_largest.add(9) == 8, "Stream add(9) failed"  # [8,9,10]
    assert kth_largest.add(4) == 8, "Stream add(4) failed"  # [8,9,10], 4 не входит

    print("Все тесты пройдены!")

    # Демонстрация
    print("\n--- Kth Largest Element ---")
    print(f"Input: nums = {nums1}, k = {k1}")
    print(f"Output (sort): {find_kth_largest_sort(nums1.copy(), k1)}")
    print(f"Output (heap): {find_kth_largest_heap(nums1.copy(), k1)}")
    print(f"Output (quickselect): {find_kth_largest_quickselect(nums1.copy(), k1)}")

    print("\n--- Сравнение сложностей ---")
    print("Подход         | Время (среднее) | Память")
    print("---------------|-----------------|--------")
    print("Сортировка     | O(n log n)      | O(1)")
    print("Min-Heap       | O(n log k)      | O(k)")
    print("QuickSelect    | O(n)            | O(1)")

    print("\n--- KthLargest Stream ---")
    print("KthLargest(3, [4, 5, 8, 2])")
    print("add(3)  -> 4  (heap: [4, 5, 8])")
    print("add(5)  -> 5  (heap: [5, 5, 8])")
    print("add(10) -> 5  (heap: [5, 8, 10])")
    print("add(9)  -> 8  (heap: [8, 9, 10])")
    print("add(4)  -> 8  (heap: [8, 9, 10])")
