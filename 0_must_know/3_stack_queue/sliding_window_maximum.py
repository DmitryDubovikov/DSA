# Sliding Window Maximum
# https://leetcode.com/problems/sliding-window-maximum/
# Частота на интервью: ★★★ (очень часто — Google, Amazon, Microsoft, Facebook)
#
# ============================================================================
# ОПИСАНИЕ ЗАДАЧИ
# ============================================================================
# Дан массив nums и размер окна k.
# Окно скользит слева направо. Каждый раз окно сдвигается на одну позицию.
# Вернуть массив максимумов для каждого положения окна.
#
# Пример:
# Input: nums = [1,3,-1,-3,5,3,6,7], k = 3
# Output: [3,3,5,5,6,7]
#
# Окно:                     Максимум:
# [1  3  -1] -3  5  3  6  7    3
#  1 [3  -1  -3] 5  3  6  7    3
#  1  3 [-1  -3  5] 3  6  7    5
#  1  3  -1 [-3  5  3] 6  7    5
#  1  3  -1  -3 [5  3  6] 7    6
#  1  3  -1  -3  5 [3  6  7]   7
#
# СЛОЖНОСТЬ:
# Наивный подход: O(n * k) — для каждого окна ищем максимум за O(k)
# Оптимальный подход: O(n) — используем Monotonic Deque (монотонную очередь)
#
# ============================================================================
# КЛЮЧЕВАЯ ИДЕЯ: MONOTONIC DEQUE (Монотонная двусторонняя очередь)
# ============================================================================
# Используем deque, в котором элементы упорядочены по убыванию.
#
# ПОЧЕМУ ЭТО РАБОТАЕТ:
# 1. Максимум всегда на левом конце (front) очереди
# 2. При добавлении нового элемента удаляем все меньшие элементы справа,
#    так как они НИКОГДА не станут максимумом (новый элемент больше И правее)
# 3. Храним индексы, чтобы удалять элементы, вышедшие за пределы окна
#
# ВИЗУАЛИЗАЦИЯ (nums = [1,3,-1,-3,5,3,6,7], k = 3):
#
# i=0: добавляем 1    deque = [0]          (индекс 0, значение 1)
# i=1: 3 > 1, удаляем 1, добавляем 3
#      deque = [1]                         (индекс 1, значение 3)
# i=2: -1 < 3, просто добавляем
#      deque = [1, 2]                      max = nums[1] = 3
# i=3: -3 < -1, просто добавляем
#      deque = [1, 2, 3]                   max = nums[1] = 3
#      индекс 1 ещё в окне (3-3+1=1)
# i=4: 5 > все, очищаем всё
#      deque = [4]                         max = 5
# и т.д.
# ============================================================================

from collections import deque


def max_sliding_window(nums: list[int], k: int) -> list[int]:
    """
    Найти максимум в каждом скользящем окне размера k.

    Используем монотонную очередь (Monotonic Deque):
    - Храним ИНДЕКСЫ элементов
    - Очередь упорядочена по убыванию значений
    - Максимум всегда на левом конце

    Время: O(n) — каждый элемент добавляется и удаляется максимум один раз
    Память: O(k) — в deque максимум k элементов

    Args:
        nums: входной массив чисел
        k: размер скользящего окна

    Returns:
        Список максимумов для каждого положения окна
    """
    if not nums or k == 0:
        return []

    if k == 1:
        return nums[:]

    # Deque хранит ИНДЕКСЫ, не значения!
    # Индексы упорядочены так, что nums[deque[0]] >= nums[deque[1]] >= ...
    dq = deque()
    result = []

    for i, num in enumerate(nums):
        # ШАГ 1: Удаляем индексы элементов, вышедших за пределы окна
        # Левая граница окна: i - k + 1
        # Если front очереди левее — удаляем
        while dq and dq[0] < i - k + 1:
            dq.popleft()

        # ШАГ 2: Удаляем все элементы меньше текущего с правого конца
        # Они никогда не станут максимумом, пока текущий элемент в окне
        while dq and nums[dq[-1]] < num:
            dq.pop()

        # ШАГ 3: Добавляем текущий индекс
        dq.append(i)

        # ШАГ 4: Записываем максимум, когда окно полностью сформировано
        # Окно сформировано начиная с i = k - 1
        if i >= k - 1:
            result.append(nums[dq[0]])

    return result


# ============================================================================
# АЛЬТЕРНАТИВНЫЕ ПОДХОДЫ
# ============================================================================

def max_sliding_window_brute_force(nums: list[int], k: int) -> list[int]:
    """
    Наивный подход: для каждого окна находим максимум.

    Время: O(n * k) — для каждого из (n-k+1) окон ищем максимум за O(k)
    Память: O(1) — не считая результата

    Используйте только для понимания задачи или при k << sqrt(n)
    """
    if not nums or k == 0:
        return []

    result = []
    for i in range(len(nums) - k + 1):
        # Находим максимум в окне [i, i+k)
        window_max = max(nums[i:i + k])
        result.append(window_max)

    return result


def max_sliding_window_heap(nums: list[int], k: int) -> list[int]:
    """
    Подход с кучей (Max Heap).

    Идея: храним все элементы окна в max-heap.
    Проблема: heap не поддерживает удаление произвольного элемента.
    Решение: "ленивое удаление" — удаляем только когда элемент на вершине.

    Время: O(n log n) в худшем случае
    Память: O(n) — в heap могут накопиться старые элементы

    Python имеет только min-heap, поэтому храним (-value, index).
    """
    import heapq

    if not nums or k == 0:
        return []

    result = []
    # Max-heap: храним (-value, index) для симуляции max-heap
    heap = []

    for i, num in enumerate(nums):
        # Добавляем текущий элемент
        heapq.heappush(heap, (-num, i))

        # "Ленивое удаление": убираем с вершины элементы вне окна
        while heap[0][1] < i - k + 1:
            heapq.heappop(heap)

        # Записываем максимум после формирования первого окна
        if i >= k - 1:
            result.append(-heap[0][0])

    return result


# ============================================================================
# ВАРИАЦИИ ЗАДАЧИ
# ============================================================================

# ----------------------------------------------------------------------------
# Вариация 1: Sliding Window Minimum
# ----------------------------------------------------------------------------
# Частота на интервью: ★★☆ (средне — часто как follow-up)

def min_sliding_window(nums: list[int], k: int) -> list[int]:
    """
    Найти МИНИМУМ в каждом скользящем окне.

    Тот же подход, но deque упорядочен по ВОЗРАСТАНИЮ.

    Время: O(n)
    Память: O(k)
    """
    if not nums or k == 0:
        return []

    dq = deque()
    result = []

    for i, num in enumerate(nums):
        # Удаляем элементы вне окна
        while dq and dq[0] < i - k + 1:
            dq.popleft()

        # Удаляем элементы БОЛЬШЕ текущего (для минимума!)
        while dq and nums[dq[-1]] > num:
            dq.pop()

        dq.append(i)

        if i >= k - 1:
            result.append(nums[dq[0]])

    return result


# ----------------------------------------------------------------------------
# Вариация 2: Sliding Window Median (LeetCode 480)
# ----------------------------------------------------------------------------
# Частота на интервью: ★★☆ (средне — сложная задача, Google любит)
#
# Эта задача значительно сложнее. Требует два heap или sorted list.
# Здесь даём упрощённую версию для понимания концепции.

def median_sliding_window_simple(nums: list[int], k: int) -> list[float]:
    """
    Найти медиану в каждом скользящем окне.

    УПРОЩЁННАЯ версия: O(n * k log k) с сортировкой каждого окна.
    Оптимальная версия требует два heap + ленивое удаление.

    Медиана для массива длины k:
    - k нечётное: средний элемент
    - k чётное: среднее двух средних
    """
    if not nums or k == 0:
        return []

    result = []

    for i in range(len(nums) - k + 1):
        window = sorted(nums[i:i + k])

        if k % 2 == 1:
            median = float(window[k // 2])
        else:
            median = (window[k // 2 - 1] + window[k // 2]) / 2.0

        result.append(median)

    return result


# ----------------------------------------------------------------------------
# Вариация 3: Количество элементов больше/меньше порога в окне
# ----------------------------------------------------------------------------
# Частота на интервью: ★☆☆ (редко — но полезный паттерн)

def count_greater_in_window(nums: list[int], k: int, threshold: int) -> list[int]:
    """
    Подсчитать количество элементов > threshold в каждом окне.

    Простой подход с поддержанием счётчика.

    Время: O(n)
    Память: O(1)
    """
    if not nums or k == 0:
        return []

    result = []
    count = 0

    for i, num in enumerate(nums):
        # Добавляем новый элемент
        if num > threshold:
            count += 1

        # Удаляем элемент, выходящий из окна
        if i >= k:
            if nums[i - k] > threshold:
                count -= 1

        # Записываем результат после формирования окна
        if i >= k - 1:
            result.append(count)

    return result


# ============================================================================
# СВЯЗАННЫЕ ЗАДАЧИ: Monotonic Stack/Queue паттерны
# ============================================================================

# ----------------------------------------------------------------------------
# Задача: Next Greater Element (LeetCode 496, 503)
# ----------------------------------------------------------------------------
# Частота на интервью: ★★★ (очень часто — классика на стек)

def next_greater_element(nums: list[int]) -> list[int]:
    """
    Для каждого элемента найти первый больший элемент справа.

    Пример:
    Input: [2, 1, 2, 4, 3]
    Output: [4, 2, 4, -1, -1]

    Используем монотонно УБЫВАЮЩИЙ стек.

    Время: O(n)
    Память: O(n)
    """
    n = len(nums)
    result = [-1] * n
    stack = []  # Храним индексы

    for i in range(n):
        # Пока текущий элемент больше элемента на вершине стека
        while stack and nums[i] > nums[stack[-1]]:
            idx = stack.pop()
            result[idx] = nums[i]

        stack.append(i)

    return result


def next_greater_element_circular(nums: list[int]) -> list[int]:
    """
    Next Greater Element в циклическом массиве (LeetCode 503).

    Пример:
    Input: [1, 2, 1]
    Output: [2, -1, 2]  (для последней 1 следующий больший — 2 в начале)

    Трюк: проходим массив дважды (2n итераций), используя i % n.

    Время: O(n)
    Память: O(n)
    """
    n = len(nums)
    result = [-1] * n
    stack = []

    # Проходим массив дважды для обработки "цикличности"
    for i in range(2 * n):
        idx = i % n

        while stack and nums[idx] > nums[stack[-1]]:
            result[stack.pop()] = nums[idx]

        # Добавляем только на первом проходе
        if i < n:
            stack.append(i)

    return result


# ----------------------------------------------------------------------------
# Задача: Daily Temperatures (LeetCode 739)
# ----------------------------------------------------------------------------
# Частота на интервью: ★★★ (очень часто — популярная задача Amazon, Google)

def daily_temperatures(temperatures: list[int]) -> list[int]:
    """
    Для каждого дня найти, через сколько дней будет теплее.

    Пример:
    Input: [73, 74, 75, 71, 69, 72, 76, 73]
    Output: [1, 1, 4, 2, 1, 1, 0, 0]

    По сути — Next Greater Element, но возвращаем расстояние.

    Время: O(n)
    Память: O(n)
    """
    n = len(temperatures)
    result = [0] * n
    stack = []  # Храним индексы дней

    for i, temp in enumerate(temperatures):
        # Пока текущая температура выше температуры на вершине стека
        while stack and temp > temperatures[stack[-1]]:
            prev_idx = stack.pop()
            result[prev_idx] = i - prev_idx  # Расстояние в днях

        stack.append(i)

    return result


# ============================================================================
# ШПАРГАЛКА: Monotonic Stack/Deque
# ============================================================================
#
# КОГДА ИСПОЛЬЗОВАТЬ:
# 1. "Найти следующий/предыдущий больший/меньший элемент"
# 2. "Максимум/минимум в скользящем окне"
# 3. "Площадь наибольшего прямоугольника в гистограмме"
# 4. "Trapping Rain Water"
#
# ТИПЫ:
# 1. Monotonic Stack (стек):
#    - Для задач типа "next greater/smaller element"
#    - Обычно не нужно удалять с обоих концов
#
# 2. Monotonic Deque (двусторонняя очередь):
#    - Для задач со скользящим окном
#    - Нужно удалять элементы, вышедшие за границу окна (с левого конца)
#
# ПОРЯДОК ЭЛЕМЕНТОВ:
# - Убывающий: для поиска МАКСИМУМОВ или СЛЕДУЮЩЕГО БОЛЬШЕГО
# - Возрастающий: для поиска МИНИМУМОВ или СЛЕДУЮЩЕГО МЕНЬШЕГО
#
# ХРАНИМ ИНДЕКСЫ, НЕ ЗНАЧЕНИЯ:
# - Позволяет проверять границы окна
# - Позволяет вычислять расстояния
#
# ============================================================================


# Tests
if __name__ == "__main__":
    # Тест основного алгоритма
    print("=== Тест max_sliding_window ===")
    assert max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    assert max_sliding_window([1], 1) == [1]
    assert max_sliding_window([1, -1], 1) == [1, -1]
    assert max_sliding_window([9, 11], 2) == [11]
    assert max_sliding_window([4, 3, 2, 1], 2) == [4, 3, 2]
    print("max_sliding_window: OK")

    # Тест наивного подхода
    print("\n=== Тест brute force ===")
    assert max_sliding_window_brute_force([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    print("max_sliding_window_brute_force: OK")

    # Тест подхода с heap
    print("\n=== Тест heap approach ===")
    assert max_sliding_window_heap([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    print("max_sliding_window_heap: OK")

    # Тест минимума в окне
    print("\n=== Тест min_sliding_window ===")
    assert min_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3) == [-1, -3, -3, -3, 3, 3]
    print("min_sliding_window: OK")

    # Тест медианы в окне
    print("\n=== Тест median_sliding_window ===")
    assert median_sliding_window_simple([1, 3, -1, -3, 5, 3, 6, 7], 3) == [1, -1, -1, 3, 5, 6]
    print("median_sliding_window_simple: OK")

    # Тест count greater
    print("\n=== Тест count_greater_in_window ===")
    # [1, 3, -1] -> 1, [3, -1, -3] -> 1, [-1, -3, 5] -> 1,
    # [-3, 5, 3] -> 2, [5, 3, 6] -> 3, [3, 6, 7] -> 3
    assert count_greater_in_window([1, 3, -1, -3, 5, 3, 6, 7], 3, 2) == [1, 1, 1, 2, 3, 3]
    print("count_greater_in_window: OK")

    # Тест next greater element
    print("\n=== Тест next_greater_element ===")
    assert next_greater_element([2, 1, 2, 4, 3]) == [4, 2, 4, -1, -1]
    assert next_greater_element([1, 2, 3, 4]) == [2, 3, 4, -1]
    assert next_greater_element([4, 3, 2, 1]) == [-1, -1, -1, -1]
    print("next_greater_element: OK")

    # Тест circular next greater
    print("\n=== Тест next_greater_element_circular ===")
    assert next_greater_element_circular([1, 2, 1]) == [2, -1, 2]
    assert next_greater_element_circular([1, 2, 3, 4, 3]) == [2, 3, 4, -1, 4]
    print("next_greater_element_circular: OK")

    # Тест daily temperatures
    print("\n=== Тест daily_temperatures ===")
    assert daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert daily_temperatures([30, 40, 50, 60]) == [1, 1, 1, 0]
    assert daily_temperatures([30, 60, 90]) == [1, 1, 0]
    print("daily_temperatures: OK")

    print("\n" + "=" * 50)
    print("Все тесты пройдены!")
    print("=" * 50)

    # Демонстрация работы алгоритма
    print("\n--- Демонстрация Sliding Window Maximum ---")
    nums = [1, 3, -1, -3, 5, 3, 6, 7]
    k = 3
    print(f"Массив: {nums}")
    print(f"Размер окна: {k}")
    print(f"\nПроцесс:")

    dq = deque()
    for i, num in enumerate(nums):
        # Показываем состояние до обработки
        window_start = max(0, i - k + 1)
        window_end = i + 1
        current_window = nums[window_start:window_end] if i >= k - 1 else nums[:i + 1]

        while dq and dq[0] < i - k + 1:
            dq.popleft()
        while dq and nums[dq[-1]] < num:
            dq.pop()
        dq.append(i)

        if i >= k - 1:
            print(f"  i={i}: окно {nums[i - k + 1:i + 1]}, "
                  f"deque_values={[nums[j] for j in dq]}, "
                  f"max={nums[dq[0]]}")

    print(f"\nРезультат: {max_sliding_window(nums, k)}")
