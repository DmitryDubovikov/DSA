# Find Median from Data Stream
# https://leetcode.com/problems/find-median-from-data-stream/
# Частота на интервью: ★★★ (очень часто — hard, но классика для FAANG)
#
# Задача: реализовать структуру данных, которая поддерживает:
#   - addNum(num): добавить число в поток
#   - findMedian(): вернуть медиану всех добавленных чисел
#
# Медиана — это "среднее" значение в отсортированном списке:
#   - Для нечётного количества: средний элемент
#   - Для чётного количества: среднее двух средних элементов
#
# Пример:
#   addNum(1), addNum(2) -> median = (1 + 2) / 2 = 1.5
#   addNum(3) -> median = 2 (средний из [1, 2, 3])
#
# ============================================================================
# КЛЮЧЕВАЯ ИДЕЯ: ДВА HEAP'А
# ============================================================================
#
# Представьте, что мы разделяем отсортированный поток на две половины:
#
#   [меньшая половина]  |  [большая половина]
#   [1, 2, 3]          |  [4, 5, 6]
#        ↑ max-heap         ↑ min-heap
#
# - max-heap хранит МЕНЬШУЮ половину (нам нужен максимум из неё)
# - min-heap хранит БОЛЬШУЮ половину (нам нужен минимум из неё)
#
# Медиана:
# - Если размеры равны: (max_heap.top + min_heap.top) / 2
# - Если не равны: берём из большего heap'а
#
# ============================================================================
# ПОЧЕМУ ЭТО РАБОТАЕТ?
# ============================================================================
#
# Инвариант: max-heap и min-heap балансируются так, что:
# 1. |len(max_heap) - len(min_heap)| ≤ 1
# 2. Все элементы в max_heap ≤ всех элементов в min_heap
#
# При этом:
# - Максимум max_heap = наибольший элемент меньшей половины
# - Минимум min_heap = наименьший элемент большей половины
# - Это и есть два "кандидата" на медиану!
#
# ============================================================================

import heapq
from typing import List


class MedianFinder:
    """
    Структура для нахождения медианы в потоке чисел.

    Используем два heap'а:
    - small: max-heap для меньшей половины (храним отрицательные значения)
    - large: min-heap для большей половины

    Инвариант: len(small) == len(large) или len(small) == len(large) + 1

    Время:
    - addNum: O(log n) — максимум 3 операции с heap
    - findMedian: O(1) — просто смотрим на вершины

    Память: O(n) — храним все элементы
    """

    def __init__(self):
        """
        Инициализация двух heap'ов.

        small — max-heap (через отрицание, т.к. heapq — min-heap)
        large — min-heap (стандартный)
        """
        self.small = []  # max-heap (храним -x, чтобы min-heap работал как max)
        self.large = []  # min-heap

    def addNum(self, num: int) -> None:
        """
        Добавляет число в структуру данных.

        Алгоритм:
        1. Добавляем в small (max-heap меньшей половины)
        2. Перемещаем максимум small в large (балансировка значений)
        3. Если large стал больше — перемещаем минимум large обратно в small

        Этот алгоритм гарантирует:
        - Все элементы small ≤ всех элементов large
        - |len(small) - len(large)| ≤ 1

        Время: O(log n) — 2-3 операции push/pop с heap
        """
        # Шаг 1: добавляем в small (max-heap через отрицание)
        heapq.heappush(self.small, -num)

        # Шаг 2: балансировка значений
        # Перемещаем максимум small в large
        # Это гарантирует, что max(small) ≤ min(large)
        max_of_small = -heapq.heappop(self.small)
        heapq.heappush(self.large, max_of_small)

        # Шаг 3: балансировка размеров
        # Если large стал больше, перемещаем его минимум в small
        if len(self.large) > len(self.small):
            min_of_large = heapq.heappop(self.large)
            heapq.heappush(self.small, -min_of_large)

    def findMedian(self) -> float:
        """
        Возвращает медиану всех добавленных чисел.

        Логика:
        - Если размеры равны: медиана = среднее вершин обоих heap'ов
        - Если small больше: медиана = вершина small

        Время: O(1) — просто доступ к вершинам
        """
        if len(self.small) > len(self.large):
            # Нечётное количество — медиана в small
            return -self.small[0]
        else:
            # Чётное количество — среднее двух средних
            return (-self.small[0] + self.large[0]) / 2


# ============================================================================
# АЛЬТЕРНАТИВНЫЙ ПОДХОД: ДОБАВЛЕНИЕ С ВЫБОРОМ HEAP'А
# ============================================================================

class MedianFinderAlternative:
    """
    Альтернативная реализация с другим алгоритмом добавления.

    Вместо всегда добавлять в small, сначала решаем, в какой heap добавить,
    а потом балансируем размеры.

    Время и память те же, но логика чуть другая.
    """

    def __init__(self):
        self.small = []  # max-heap (храним -x)
        self.large = []  # min-heap

    def addNum(self, num: int) -> None:
        """
        Добавляет число с выбором heap'а.

        Логика:
        1. Если large пуст или num ≥ min(large) — добавляем в large
        2. Иначе — добавляем в small
        3. Балансируем размеры
        """
        # Решаем, куда добавить
        if not self.large or num >= self.large[0]:
            heapq.heappush(self.large, num)
        else:
            heapq.heappush(self.small, -num)

        # Балансировка размеров: small может быть больше на 1
        if len(self.large) > len(self.small) + 1:
            heapq.heappush(self.small, -heapq.heappop(self.large))
        elif len(self.small) > len(self.large):
            heapq.heappush(self.large, -heapq.heappop(self.small))

    def findMedian(self) -> float:
        """Та же логика, что и в основной реализации."""
        if len(self.large) > len(self.small):
            return self.large[0]
        else:
            return (-self.small[0] + self.large[0]) / 2


# ============================================================================
# ВИЗУАЛИЗАЦИЯ РАБОТЫ АЛГОРИТМА
# ============================================================================
#
# Добавляем: 5, 2, 8, 1, 9
#
# add(5):
#   small: [-5] (max=5)
#   large: []
#   После балансировки: small=[], large=[5]
#   После размера: small=[-5], large=[]
#   Медиана: 5
#
# add(2):
#   small: [-5], push(-2) -> [-5, -2]
#   Балансировка: pop(-5), push(5) в large
#   small: [-2], large: [5]
#   Размеры равны — ОК
#   Медиана: (2 + 5) / 2 = 3.5
#
# add(8):
#   small: [-2], push(-8) -> [-8, -2]
#   Балансировка: pop(-8), push(8) в large
#   small: [-2], large: [5, 8]
#   large > small — перемещаем: small=[-5, -2], large=[8]
#   Медиана: 5
#
# add(1):
#   small: [-5, -2], push(-1) -> [-5, -2, -1]
#   Балансировка: pop(-5), push(5) в large
#   small: [-2, -1], large: [5, 8]
#   Размеры равны — ОК
#   Медиана: (2 + 5) / 2 = 3.5
#
# add(9):
#   small: [-2, -1], push(-9) -> [-9, -2, -1]
#   Балансировка: pop(-9), push(9) в large
#   small: [-2, -1], large: [5, 8, 9]
#   large > small — перемещаем: small=[-5, -2, -1], large=[8, 9]
#   Медиана: 5
#
# ============================================================================


# ============================================================================
# СРАВНЕНИЕ С ДРУГИМИ ПОДХОДАМИ
# ============================================================================
#
# Подход                  | addNum    | findMedian | Память | Примечания
# ------------------------|-----------|------------|--------|------------------
# Два Heap'а              | O(log n)  | O(1)       | O(n)   | Оптимально для интервью
# Сортированный список    | O(n)      | O(1)       | O(n)   | Вставка дорогая
# Самобалансирующееся BST | O(log n)  | O(log n)   | O(n)   | Сложнее реализовать
# Bucket Sort approach    | O(1)*     | O(n)       | O(n)   | Если ограниченный диапазон
#
# * amortized для bucket подхода
#
# ============================================================================


# ============================================================================
# FOLLOW-UP ВОПРОСЫ НА ИНТЕРВЬЮ
# ============================================================================

def sliding_window_median(nums: List[int], k: int) -> List[float]:
    """
    Sliding Window Median (LeetCode 480)
    Частота: ★★☆ (hard)

    Найти медиану для каждого окна размера k.

    Пример:
        nums = [1,3,-1,-3,5,3,6,7], k = 3
        Окно [1,3,-1], медиана = 1
        Окно [3,-1,-3], медиана = -1
        ...

    Подход: адаптируем два heap'а для удаления элементов.
    Проблема: heapq не поддерживает удаление за O(log n).
    Решение: "ленивое удаление" — помечаем удалённые, удаляем при извлечении.

    Время: O(n log k)
    Память: O(k)

    Здесь приведена упрощённая версия через sortedcontainers.
    Для интервью можно использовать lazy deletion подход.
    """
    from sortedcontainers import SortedList

    result = []
    window = SortedList()

    for i, num in enumerate(nums):
        window.add(num)

        # Удаляем элемент, выходящий из окна
        if i >= k:
            window.remove(nums[i - k])

        # Вычисляем медиану, когда окно заполнено
        if i >= k - 1:
            if k % 2 == 1:
                result.append(float(window[k // 2]))
            else:
                result.append((window[k // 2 - 1] + window[k // 2]) / 2)

    return result


# ============================================================================
# ЕСЛИ ДАННЫЕ ОГРАНИЧЕНЫ ДИАПАЗОНОМ
# ============================================================================

class MedianFinderBounded:
    """
    Вариация для случая, когда числа в ограниченном диапазоне [0, 100].

    Идея: используем counting sort подход.
    Храним количество каждого числа, медиану находим проходом.

    Время: O(1) addNum, O(range) findMedian
    Память: O(range)

    Применение: если range << n (например, оценки 1-5, возраст 0-120)
    """

    def __init__(self, max_val: int = 100):
        self.counts = [0] * (max_val + 1)
        self.total = 0

    def addNum(self, num: int) -> None:
        self.counts[num] += 1
        self.total += 1

    def findMedian(self) -> float:
        # Находим позицию(и) медианы
        if self.total % 2 == 1:
            target = self.total // 2 + 1
            count = 0
            for i, c in enumerate(self.counts):
                count += c
                if count >= target:
                    return float(i)
        else:
            target1 = self.total // 2
            target2 = target1 + 1
            count = 0
            first = second = -1
            for i, c in enumerate(self.counts):
                count += c
                if first == -1 and count >= target1:
                    first = i
                if count >= target2:
                    second = i
                    break
            return (first + second) / 2


# ============================================================================
# ТЕСТЫ
# ============================================================================

if __name__ == "__main__":
    # Тест 1: базовый случай
    mf = MedianFinder()
    mf.addNum(1)
    mf.addNum(2)
    assert mf.findMedian() == 1.5, "Test 1.1 failed"
    mf.addNum(3)
    assert mf.findMedian() == 2.0, "Test 1.2 failed"

    # Тест 2: один элемент
    mf2 = MedianFinder()
    mf2.addNum(5)
    assert mf2.findMedian() == 5.0, "Test 2 failed"

    # Тест 3: убывающая последовательность
    mf3 = MedianFinder()
    for num in [5, 4, 3, 2, 1]:
        mf3.addNum(num)
    assert mf3.findMedian() == 3.0, "Test 3 failed"

    # Тест 4: возрастающая последовательность
    mf4 = MedianFinder()
    for num in [1, 2, 3, 4, 5]:
        mf4.addNum(num)
    assert mf4.findMedian() == 3.0, "Test 4 failed"

    # Тест 5: альтернативная реализация
    mf5 = MedianFinderAlternative()
    mf5.addNum(1)
    mf5.addNum(2)
    assert mf5.findMedian() == 1.5, "Test 5.1 failed"
    mf5.addNum(3)
    assert mf5.findMedian() == 2.0, "Test 5.2 failed"

    # Тест 6: отрицательные числа
    mf6 = MedianFinder()
    mf6.addNum(-1)
    mf6.addNum(-2)
    mf6.addNum(-3)
    assert mf6.findMedian() == -2.0, "Test 6 failed"

    # Тест 7: дубликаты
    mf7 = MedianFinder()
    for _ in range(5):
        mf7.addNum(2)
    assert mf7.findMedian() == 2.0, "Test 7 failed"

    # Тест 8: bounded version
    mf8 = MedianFinderBounded(100)
    mf8.addNum(1)
    mf8.addNum(2)
    assert mf8.findMedian() == 1.5, "Test 8.1 failed"
    mf8.addNum(3)
    assert mf8.findMedian() == 2.0, "Test 8.2 failed"

    print("Все тесты пройдены!")

    # Демонстрация
    print("\n--- Find Median from Data Stream ---")
    demo = MedianFinder()
    numbers = [5, 2, 8, 1, 9, 3]
    print(f"Добавляем числа: {numbers}")
    for num in numbers:
        demo.addNum(num)
        print(f"  add({num}) -> median = {demo.findMedian()}")

    print("\n--- Как это работает ---")
    print("Два heap'а разделяют числа на две половины:")
    print("  small (max-heap): меньшая половина")
    print("  large (min-heap): большая половина")
    print()
    print("Инвариант: max(small) ≤ min(large)")
    print("Медиана = среднее между вершинами heap'ов")

    print("\n--- Сложности ---")
    print("addNum:     O(log n)")
    print("findMedian: O(1)")
    print("Память:     O(n)")
