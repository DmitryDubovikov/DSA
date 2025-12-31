# Top K Frequent Elements
# https://leetcode.com/problems/top-k-frequent-elements/
# Частота на интервью: ★★★ (очень часто — классика на heap и hashmap)
#
# Задача: дан массив чисел nums и число k. Вернуть k самых частых элементов.
#
# Пример:
#   Input: nums = [1,1,1,2,2,3], k = 2
#   Output: [1, 2]  (1 встречается 3 раза, 2 встречается 2 раза)
#
# ============================================================================
# ПОДХОДЫ К РЕШЕНИЮ
# ============================================================================
#
# 1. Сортировка по частоте: O(n log n) — просто, но не оптимально
# 2. Min-Heap размера k: O(n log k) — оптимально для k << n
# 3. Bucket Sort: O(n) — самый быстрый, но больше памяти
# 4. QuickSelect: O(n) в среднем — как в Kth Largest
#
# На интервью обычно просят подход 2 (heap) — он показывает понимание
# структур данных и даёт хорошую сложность.
#
# ============================================================================
# ПОЧЕМУ MIN-HEAP, А НЕ MAX-HEAP?
# ============================================================================
#
# Интуитивно кажется, что нужен max-heap, но это неэффективно:
# - Max-heap: добавляем все n элементов, потом извлекаем k → O(n log n)
# - Min-heap размера k: поддерживаем только k элементов → O(n log k)
#
# Идея min-heap: держим k элементов с НАИБОЛЬШИМИ частотами.
# Когда приходит новый элемент с большей частотой, чем минимум в куче —
# выбрасываем минимум и добавляем новый.
#
# В итоге в куче остаются ровно k самых частых элементов!
#
# ============================================================================

import heapq
from collections import Counter
from typing import List


def top_k_frequent_heap(nums: List[int], k: int) -> List[int]:
    """
    Решение через Min-Heap размера k.

    Алгоритм:
    1. Считаем частоту каждого элемента через Counter: O(n)
    2. Поддерживаем min-heap размера k с самыми частыми элементами
    3. Для каждого элемента:
       - Если heap < k: просто добавляем
       - Если частота > минимума в heap: заменяем минимум
    4. Возвращаем элементы из heap

    Время: O(n log k)
           - Counter: O(n)
           - Для каждого уникального элемента (≤ n): push/pop в heap O(log k)
           - Итого: O(n) + O(n log k) = O(n log k)

    Память: O(n) для Counter + O(k) для heap = O(n)

    Почему O(n log k) лучше O(n log n)?
    - При k = 10, n = 1_000_000: log(10) ≈ 3.3 vs log(1M) ≈ 20
    - Разница в ~6 раз!
    """
    # Шаг 1: подсчёт частот
    count = Counter(nums)

    # Шаг 2: min-heap из пар (частота, элемент)
    # heapq в Python — это min-heap, сортирует по первому элементу кортежа
    heap = []

    for num, freq in count.items():
        # Добавляем в heap
        heapq.heappush(heap, (freq, num))

        # Если heap переполнен — удаляем минимальный элемент
        # (тот, у которого наименьшая частота)
        if len(heap) > k:
            heapq.heappop(heap)

    # Шаг 3: извлекаем элементы из heap
    # heap содержит k элементов с наибольшими частотами
    return [num for freq, num in heap]


def top_k_frequent_bucket_sort(nums: List[int], k: int) -> List[int]:
    """
    Решение через Bucket Sort — O(n) по времени.

    Идея: используем частоту как индекс массива!

    Максимальная частота элемента не может превышать n (длину массива).
    Создаём массив из n+1 "корзин", где bucket[i] содержит все элементы
    с частотой i.

    Алгоритм:
    1. Считаем частоты: O(n)
    2. Распределяем по корзинам: O(n)
    3. Собираем k элементов с конца (от высоких частот к низким): O(n)

    Время: O(n) — линейное!
    Память: O(n) — для корзин

    Когда использовать:
    - Когда k близко к n (много уникальных элементов)
    - Когда нужна гарантированная O(n), а не O(n log k)
    """
    count = Counter(nums)
    n = len(nums)

    # Создаём корзины: bucket[i] = список элементов с частотой i
    # Индексы от 0 до n (частота не может быть > n)
    buckets = [[] for _ in range(n + 1)]

    for num, freq in count.items():
        buckets[freq].append(num)

    # Собираем k элементов, начиная с самых частых
    result = []
    for freq in range(n, 0, -1):  # От n до 1 (от высокой частоты к низкой)
        for num in buckets[freq]:
            result.append(num)
            if len(result) == k:
                return result

    return result


def top_k_frequent_counter_most_common(nums: List[int], k: int) -> List[int]:
    """
    Однострочное решение через Counter.most_common().

    Counter.most_common(k) использует heapq.nlargest под капотом,
    что даёт O(n log k) — то же, что и наше heap решение.

    Это "питонический" способ, но на интервью обычно просят
    реализовать алгоритм самостоятельно.

    Время: O(n log k)
    Память: O(n)
    """
    return [num for num, freq in Counter(nums).most_common(k)]


# ============================================================================
# СРАВНЕНИЕ ПОДХОДОВ
# ============================================================================
#
# Подход              | Время      | Память | Когда использовать
# --------------------|------------|--------|-----------------------------
# Сортировка          | O(n log n) | O(n)   | Простота важнее скорости
# Min-Heap размера k  | O(n log k) | O(n)   | k << n, классика интервью
# Bucket Sort         | O(n)       | O(n)   | Нужна гарантированная O(n)
# Counter.most_common | O(n log k) | O(n)   | Продакшн код, не интервью
#
# ============================================================================


# ============================================================================
# ВАРИАЦИИ ЗАДАЧИ (часто спрашивают как follow-up)
# ============================================================================

def top_k_frequent_words(words: List[str], k: int) -> List[str]:
    """
    Top K Frequent Words (LeetCode 692)
    Частота: ★★☆

    То же самое, но для слов. Дополнительное условие: при одинаковой
    частоте слова должны быть отсортированы лексикографически.

    Хитрость: в heap храним (-freq, word), чтобы:
    - По частоте сортировка была от большего к меньшему (через отрицание)
    - При равных частотах сортировка по слову была лексикографической

    Но мы используем min-heap размера k, поэтому логика инвертируется:
    - Храним (freq, word) — меньшие частоты вылетают первыми
    - Для слов: при равных частотах хотим оставить "меньшие" лексикографически,
      значит "большие" должны вылетать → инвертируем сравнение слов

    Время: O(n log k)
    Память: O(n)
    """
    count = Counter(words)

    # Трюк: для min-heap размера k при одинаковой частоте
    # хотим вытеснять лексикографически бОльшие слова
    # Используем класс-обёртку для кастомного сравнения
    class WordFreq:
        def __init__(self, freq, word):
            self.freq = freq
            self.word = word

        def __lt__(self, other):
            # Сначала по частоте (меньшая частота — меньше, вылетит первой)
            # При равной частоте: лексикографически бОльшее слово — "меньше"
            # (чтобы оно вылетело первым, оставив меньшие слова)
            if self.freq != other.freq:
                return self.freq < other.freq
            return self.word > other.word  # Инверсия!

    heap = []
    for word, freq in count.items():
        heapq.heappush(heap, WordFreq(freq, word))
        if len(heap) > k:
            heapq.heappop(heap)

    # Извлекаем в обратном порядке (от меньшей частоты к большей)
    result = []
    while heap:
        result.append(heapq.heappop(heap).word)

    # Разворачиваем для правильного порядка
    return result[::-1]


def k_closest_points(points: List[List[int]], k: int) -> List[List[int]]:
    """
    K Closest Points to Origin (LeetCode 973)
    Частота: ★★★

    Найти k точек, ближайших к началу координат (0, 0).
    Расстояние: sqrt(x² + y²), но можно сравнивать x² + y² (без sqrt).

    Используем max-heap размера k:
    - Храним k ближайших точек
    - Если новая точка ближе, чем самая дальняя в heap — заменяем

    Для max-heap в Python: храним отрицательное расстояние.

    Время: O(n log k)
    Память: O(k)
    """
    # Max-heap через отрицательные значения
    heap = []

    for x, y in points:
        dist = x * x + y * y  # Квадрат расстояния (sqrt не нужен для сравнения)

        if len(heap) < k:
            heapq.heappush(heap, (-dist, x, y))
        elif -dist > heap[0][0]:  # Новая точка ближе, чем самая дальняя в heap
            heapq.heapreplace(heap, (-dist, x, y))

    return [[x, y] for _, x, y in heap]


# ============================================================================
# ТЕСТЫ
# ============================================================================

if __name__ == "__main__":
    # Тест 1: базовый случай
    nums1 = [1, 1, 1, 2, 2, 3]
    k1 = 2
    result1 = top_k_frequent_heap(nums1, k1)
    assert set(result1) == {1, 2}, f"Test 1 failed: {result1}"

    # Тест 2: один элемент
    nums2 = [1]
    k2 = 1
    result2 = top_k_frequent_heap(nums2, k2)
    assert result2 == [1], f"Test 2 failed: {result2}"

    # Тест 3: все элементы с одинаковой частотой
    nums3 = [1, 2, 3, 4]
    k3 = 2
    result3 = top_k_frequent_heap(nums3, k3)
    assert len(result3) == 2, f"Test 3 failed: {result3}"

    # Тест 4: bucket sort
    result4 = top_k_frequent_bucket_sort(nums1, k1)
    assert set(result4) == {1, 2}, f"Test 4 (bucket sort) failed: {result4}"

    # Тест 5: Counter.most_common
    result5 = top_k_frequent_counter_most_common(nums1, k1)
    assert set(result5) == {1, 2}, f"Test 5 (most_common) failed: {result5}"

    # Тест 6: top k frequent words
    words = ["i", "love", "leetcode", "i", "love", "coding"]
    k6 = 2
    result6 = top_k_frequent_words(words, k6)
    assert result6 == ["i", "love"], f"Test 6 (words) failed: {result6}"

    # Тест 7: k closest points
    points = [[1, 3], [-2, 2], [5, 8], [0, 1]]
    k7 = 2
    result7 = k_closest_points(points, k7)
    # [0,1] и [-2,2] — ближайшие (расстояния 1 и 8)
    result7_set = {tuple(p) for p in result7}
    assert result7_set == {(0, 1), (-2, 2)}, f"Test 7 (points) failed: {result7}"

    print("Все тесты пройдены!")

    # Демонстрация
    print("\n--- Top K Frequent Elements ---")
    print(f"Input: nums = {nums1}, k = {k1}")
    print(f"Output (heap): {top_k_frequent_heap(nums1, k1)}")
    print(f"Output (bucket): {top_k_frequent_bucket_sort(nums1, k1)}")

    print("\n--- Top K Frequent Words ---")
    print(f"Input: words = {words}, k = {k6}")
    print(f"Output: {top_k_frequent_words(words, k6)}")

    print("\n--- K Closest Points ---")
    print(f"Input: points = {points}, k = {k7}")
    print(f"Output: {k_closest_points(points, k7)}")
