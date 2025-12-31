# Merge Intervals Pattern
# Работа с интервалами — классическая тема для интервью!
#
# ============================================================================
# КЛЮЧЕВЫЕ КОНЦЕПЦИИ
# ============================================================================
# 1. Интервал [a, b] — отрезок от a до b включительно
# 2. Пересечение: [1, 3] и [2, 6] пересекаются → [2, 3]
# 3. Объединение: [1, 3] и [2, 6] объединяются → [1, 6]
# 4. Интервалы НЕ пересекаются, если: a.end < b.start или b.end < a.start
#
# УНИВЕРСАЛЬНЫЙ ПРИЁМ:
# Сортировка по началу интервала решает большинство задач!
# После сортировки можно обрабатывать интервалы последовательно.
#
# СЛОЖНОСТЬ (типичная):
# - Время: O(n log n) — из-за сортировки
# - Память: O(n) — для результата
#
# ============================================================================

import heapq
from typing import Optional


# ============================================================================
# ОСНОВНЫЕ ЗАДАЧИ
# ============================================================================

# ----------------------------------------------------------------------------
# Задача 1: Merge Intervals (LeetCode 56)
# https://leetcode.com/problems/merge-intervals/
# Частота на интервью: ★★★ (очень часто — Facebook, Google, Microsoft, must know)
# ----------------------------------------------------------------------------

def merge(intervals: list[list[int]]) -> list[list[int]]:
    """
    Объединить все пересекающиеся интервалы.

    Пример:
    Input: [[1,3], [2,6], [8,10], [15,18]]
    Output: [[1,6], [8,10], [15,18]]

    КЛЮЧЕВАЯ ИДЕЯ:
    1. Сортируем по началу интервала
    2. Для каждого интервала проверяем: пересекается ли он с предыдущим?
       - Если да (start <= prev_end): расширяем предыдущий
       - Если нет: добавляем новый интервал в результат

    ВИЗУАЛИЗАЦИЯ (после сортировки):
    [1----3]
       [2-------6]     <- пересекается с [1,3], объединяем в [1,6]
                 [8--10]  <- не пересекается, добавляем
                           [15--18]  <- не пересекается, добавляем

    Время: O(n log n) — сортировка
    Память: O(n) — результат (или O(log n) если не считать результат)
    """
    if not intervals:
        return []

    # Сортируем по началу интервала
    intervals.sort(key=lambda x: x[0])

    # Начинаем с первого интервала
    merged = [intervals[0]]

    for i in range(1, len(intervals)):
        current = intervals[i]
        last = merged[-1]

        # Проверяем пересечение: start текущего <= end предыдущего
        if current[0] <= last[1]:
            # Пересекаются! Расширяем последний интервал
            # Берём максимум из концов (текущий может быть внутри предыдущего)
            last[1] = max(last[1], current[1])
        else:
            # Не пересекаются — добавляем новый
            merged.append(current)

    return merged


# ----------------------------------------------------------------------------
# Задача 2: Insert Interval (LeetCode 57)
# https://leetcode.com/problems/insert-interval/
# Частота на интервью: ★★★ (очень часто — Google, LinkedIn)
# ----------------------------------------------------------------------------

def insert(intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
    """
    Вставить новый интервал в отсортированный список и объединить при необходимости.

    Пример:
    Input: intervals = [[1,2], [3,5], [6,7], [8,10], [12,16]], newInterval = [4,8]
    Output: [[1,2], [3,10], [12,16]]

    КЛЮЧЕВАЯ ИДЕЯ:
    Разделяем интервалы на 3 группы:
    1. Полностью ДО нового (end < newInterval.start) — добавляем как есть
    2. Пересекаются с новым — объединяем в один
    3. Полностью ПОСЛЕ нового (start > newInterval.end) — добавляем как есть

    Время: O(n)
    Память: O(n)
    """
    result = []
    i = 0
    n = len(intervals)

    # 1. Добавляем все интервалы, которые заканчиваются ДО начала нового
    while i < n and intervals[i][1] < newInterval[0]:
        result.append(intervals[i])
        i += 1

    # 2. Объединяем все пересекающиеся интервалы с новым
    while i < n and intervals[i][0] <= newInterval[1]:
        newInterval[0] = min(newInterval[0], intervals[i][0])
        newInterval[1] = max(newInterval[1], intervals[i][1])
        i += 1
    result.append(newInterval)

    # 3. Добавляем все интервалы, которые начинаются ПОСЛЕ конца нового
    while i < n:
        result.append(intervals[i])
        i += 1

    return result


# ----------------------------------------------------------------------------
# Задача 3: Non-overlapping Intervals (LeetCode 435)
# https://leetcode.com/problems/non-overlapping-intervals/
# Частота на интервью: ★★☆ (средне — классика Greedy, Activity Selection)
# ----------------------------------------------------------------------------

def erase_overlap_intervals(intervals: list[list[int]]) -> int:
    """
    Найти минимальное количество интервалов для удаления,
    чтобы оставшиеся НЕ пересекались.

    Пример:
    Input: [[1,2], [2,3], [3,4], [1,3]]
    Output: 1 (удаляем [1,3], остаются [1,2], [2,3], [3,4])

    КЛЮЧЕВАЯ ИДЕЯ: Жадный алгоритм (Greedy)

    Сортируем по КОНЦУ интервала!
    Почему по концу? Чем раньше заканчивается интервал,
    тем больше "места" остаётся для следующих.

    Это классическая задача выбора активностей (Activity Selection).

    Время: O(n log n)
    Память: O(1) — если не считать сортировку
    """
    if not intervals:
        return 0

    # Сортируем по КОНЦУ интервала
    intervals.sort(key=lambda x: x[1])

    # Конец последнего "оставленного" интервала
    prev_end = intervals[0][1]
    count = 0  # Количество удалённых

    for i in range(1, len(intervals)):
        # Если текущий начинается ДО конца предыдущего — пересечение!
        if intervals[i][0] < prev_end:
            # Удаляем текущий (он заканчивается позже или так же)
            count += 1
        else:
            # Не пересекается — обновляем prev_end
            prev_end = intervals[i][1]

    return count


# ----------------------------------------------------------------------------
# Задача 4: Meeting Rooms (LeetCode 252)
# https://leetcode.com/problems/meeting-rooms/
# Частота на интервью: ★★☆ (средне — часто как разминка перед Meeting Rooms II)
# ----------------------------------------------------------------------------

def can_attend_meetings(intervals: list[list[int]]) -> bool:
    """
    Может ли человек посетить все встречи?
    (т.е. не пересекаются ли интервалы)

    Пример:
    Input: [[0,30], [5,10], [15,20]]
    Output: False (встречи [0,30] и [5,10] пересекаются)

    КЛЮЧЕВАЯ ИДЕЯ:
    Сортируем и проверяем: начало каждой встречи >= конца предыдущей?

    Время: O(n log n)
    Память: O(1)
    """
    if len(intervals) <= 1:
        return True

    # Сортируем по началу
    intervals.sort(key=lambda x: x[0])

    for i in range(1, len(intervals)):
        # Если начало текущей < конца предыдущей — пересечение!
        if intervals[i][0] < intervals[i - 1][1]:
            return False

    return True


# ----------------------------------------------------------------------------
# Задача 5: Meeting Rooms II (LeetCode 253) - ВАЖНАЯ!
# https://leetcode.com/problems/meeting-rooms-ii/
# Частота на интервью: ★★★ (очень часто — Facebook, Google, Amazon, Bloomberg)
# ----------------------------------------------------------------------------

def min_meeting_rooms(intervals: list[list[int]]) -> int:
    """
    Найти минимальное количество переговорок для всех встреч.

    Пример:
    Input: [[0,30], [5,10], [15,20]]
    Output: 2 (нужны 2 комнаты: одна для [0,30], другая для [5,10] и [15,20])

    ПОДХОД 1: Min-Heap (приоритетная очередь)

    Идея: Храним в heap времена окончания занятых комнат.
    - Для каждой встречи проверяем: освободилась ли какая-то комната?
      (heap[0] <= start текущей встречи)
    - Если да — используем её (pop старое время, push новое)
    - Если нет — нужна новая комната (просто push)

    Время: O(n log n)
    Память: O(n)
    """
    if not intervals:
        return 0

    # Сортируем по началу встречи
    intervals.sort(key=lambda x: x[0])

    # Min-heap хранит времена окончания занятых комнат
    heap = []

    for interval in intervals:
        start, end = interval

        # Если есть свободная комната (самая ранняя освобождается до start)
        if heap and heap[0] <= start:
            heapq.heappop(heap)  # Освобождаем эту комнату

        # Занимаем комнату (новую или освободившуюся)
        heapq.heappush(heap, end)

    # Размер heap = количество одновременно занятых комнат
    return len(heap)


def min_meeting_rooms_two_pointers(intervals: list[list[int]]) -> int:
    """
    ПОДХОД 2: Два указателя

    Идея: Разделяем события на "начало" и "конец".
    - При начале встречи +1 комната
    - При конце встречи -1 комната
    - Максимум одновременно занятых = ответ

    Время: O(n log n)
    Память: O(n)
    """
    if not intervals:
        return 0

    # Разделяем на списки начал и концов
    starts = sorted([i[0] for i in intervals])
    ends = sorted([i[1] for i in intervals])

    rooms = 0
    max_rooms = 0
    s, e = 0, 0  # Указатели

    while s < len(intervals):
        if starts[s] < ends[e]:
            # Начинается новая встреча до окончания какой-либо
            rooms += 1
            s += 1
        else:
            # Какая-то встреча закончилась
            rooms -= 1
            e += 1

        max_rooms = max(max_rooms, rooms)

    return max_rooms


# ----------------------------------------------------------------------------
# Задача 6: Interval List Intersections (LeetCode 986)
# https://leetcode.com/problems/interval-list-intersections/
# Частота на интервью: ★★☆ (средне — Facebook, хорошо для Two Pointers)
# ----------------------------------------------------------------------------

def interval_intersection(
    firstList: list[list[int]],
    secondList: list[list[int]]
) -> list[list[int]]:
    """
    Найти пересечения двух списков интервалов.
    Оба списка уже отсортированы и не имеют внутренних пересечений.

    Пример:
    Input: firstList = [[0,2],[5,10],[13,23],[24,25]]
           secondList = [[1,5],[8,12],[15,24],[25,26]]
    Output: [[1,2],[5,5],[8,10],[15,23],[24,24],[25,25]]

    КЛЮЧЕВАЯ ИДЕЯ: Два указателя

    Для двух интервалов A и B:
    - Пересечение: [max(A.start, B.start), min(A.end, B.end)]
    - Пересечение существует, если max_start <= min_end

    После проверки двигаем указатель на интервал, который заканчивается раньше.

    Время: O(m + n)
    Память: O(m + n) — для результата
    """
    result = []
    i, j = 0, 0

    while i < len(firstList) and j < len(secondList):
        a_start, a_end = firstList[i]
        b_start, b_end = secondList[j]

        # Находим пересечение
        start = max(a_start, b_start)
        end = min(a_end, b_end)

        # Если пересечение существует
        if start <= end:
            result.append([start, end])

        # Двигаем указатель на интервал, который заканчивается раньше
        if a_end < b_end:
            i += 1
        else:
            j += 1

    return result


# ----------------------------------------------------------------------------
# Задача 7: Employee Free Time (LeetCode 759) - HARD!
# https://leetcode.com/problems/employee-free-time/
# Частота на интервью: ★★☆ (средне — Airbnb, DoorDash, комбинация паттернов)
# ----------------------------------------------------------------------------

def employee_free_time(schedule: list[list[list[int]]]) -> list[list[int]]:
    """
    Найти общее свободное время для всех сотрудников.

    schedule[i] — список рабочих интервалов i-го сотрудника.

    Пример:
    Input: [[[1,2],[5,6]], [[1,3]], [[4,10]]]
    Output: [[3,4]]

    Объяснение:
    - Сотрудник 1: работает [1,2] и [5,6]
    - Сотрудник 2: работает [1,3]
    - Сотрудник 3: работает [4,10]
    - Все вместе заняты: [1,3] и [4,10]
    - Общее свободное время: [3,4]

    КЛЮЧЕВАЯ ИДЕЯ:
    1. Собираем все интервалы в один список
    2. Объединяем пересекающиеся (merge intervals)
    3. Промежутки между объединёнными — свободное время

    Время: O(n log n) — где n = общее число интервалов
    Память: O(n)
    """
    # Собираем все интервалы
    all_intervals = []
    for employee in schedule:
        all_intervals.extend(employee)

    # Сортируем по началу
    all_intervals.sort(key=lambda x: x[0])

    # Объединяем пересекающиеся
    merged = [all_intervals[0]]
    for interval in all_intervals[1:]:
        if interval[0] <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], interval[1])
        else:
            merged.append(interval)

    # Находим промежутки между объединёнными интервалами
    free_time = []
    for i in range(1, len(merged)):
        free_time.append([merged[i - 1][1], merged[i][0]])

    return free_time


# ============================================================================
# ДОПОЛНИТЕЛЬНЫЕ ЗАДАЧИ
# ============================================================================

# ----------------------------------------------------------------------------
# Задача 8: Minimum Number of Arrows to Burst Balloons (LeetCode 452)
# https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/
# Частота на интервью: ★★☆ (средне — Microsoft, вариация Activity Selection)
# ----------------------------------------------------------------------------

def find_min_arrow_shots(points: list[list[int]]) -> int:
    """
    Минимальное количество стрел, чтобы лопнуть все шарики.
    Шарик — интервал [xstart, xend]. Стрела в точке x лопает все шарики,
    где xstart <= x <= xend.

    Пример:
    Input: [[10,16],[2,8],[1,6],[7,12]]
    Output: 2 (стрелы в x=6 и x=11)

    КЛЮЧЕВАЯ ИДЕЯ:
    То же, что "максимум непересекающихся интервалов".
    Сортируем по концу, жадно выбираем.

    Время: O(n log n)
    Память: O(1)
    """
    if not points:
        return 0

    # Сортируем по концу интервала
    points.sort(key=lambda x: x[1])

    arrows = 1
    arrow_pos = points[0][1]  # Позиция текущей стрелы

    for balloon in points[1:]:
        # Если шарик начинается после позиции стрелы — нужна новая стрела
        if balloon[0] > arrow_pos:
            arrows += 1
            arrow_pos = balloon[1]

    return arrows


# ----------------------------------------------------------------------------
# Задача 9: Summary Ranges (LeetCode 228)
# https://leetcode.com/problems/summary-ranges/
# Частота на интервью: ★☆☆ (редко — простая, иногда как разминка)
# ----------------------------------------------------------------------------

def summary_ranges(nums: list[int]) -> list[str]:
    """
    Преобразовать отсортированный массив уникальных чисел в список диапазонов.

    Пример:
    Input: [0, 1, 2, 4, 5, 7]
    Output: ["0->2", "4->5", "7"]

    Время: O(n)
    Память: O(n)
    """
    if not nums:
        return []

    result = []
    start = nums[0]

    for i in range(1, len(nums)):
        # Если текущее число не продолжает последовательность
        if nums[i] != nums[i - 1] + 1:
            # Закрываем текущий диапазон
            if start == nums[i - 1]:
                result.append(str(start))
            else:
                result.append(f"{start}->{nums[i - 1]}")
            start = nums[i]

    # Не забываем последний диапазон
    if start == nums[-1]:
        result.append(str(start))
    else:
        result.append(f"{start}->{nums[-1]}")

    return result


# ----------------------------------------------------------------------------
# Задача 10: Data Stream as Disjoint Intervals (LeetCode 352) - HARD!
# https://leetcode.com/problems/data-stream-as-disjoint-intervals/
# Частота на интервью: ★☆☆ (редко — но полезна для понимания TreeMap/SortedList)
# ----------------------------------------------------------------------------

class SummaryRanges:
    """
    Добавление чисел в поток и получение текущих диапазонов.

    Пример:
    add(1) -> [[1,1]]
    add(3) -> [[1,1], [3,3]]
    add(7) -> [[1,1], [3,3], [7,7]]
    add(2) -> [[1,3], [7,7]]  # 2 соединило 1 и 3
    add(6) -> [[1,3], [6,7]]  # 6 соединился с 7

    ПОДХОД: Сортированный список + бинарный поиск

    Для оптимальной реализации нужен TreeMap или SortedList,
    но для понимания покажем простой подход.
    """

    def __init__(self):
        self.intervals = []

    def addNum(self, value: int) -> None:
        """
        Добавляем число и объединяем при необходимости.

        Время: O(n) в худшем случае
        """
        new_interval = [value, value]

        # Находим позицию для вставки
        result = []
        inserted = False

        for interval in self.intervals:
            # Если новый интервал после текущего
            if new_interval[0] > interval[1] + 1:
                result.append(interval)
            # Если новый интервал до текущего
            elif new_interval[1] < interval[0] - 1:
                if not inserted:
                    result.append(new_interval)
                    inserted = True
                result.append(interval)
            # Пересечение или соседство — объединяем
            else:
                new_interval[0] = min(new_interval[0], interval[0])
                new_interval[1] = max(new_interval[1], interval[1])

        if not inserted:
            result.append(new_interval)

        self.intervals = result

    def getIntervals(self) -> list[list[int]]:
        return self.intervals


# Tests
if __name__ == "__main__":
    # Тест merge intervals
    assert merge([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert merge([[1, 4], [4, 5]]) == [[1, 5]]
    assert merge([[1, 4], [0, 4]]) == [[0, 4]]
    print("merge: OK")

    # Тест insert interval
    assert insert([[1, 3], [6, 9]], [2, 5]) == [[1, 5], [6, 9]]
    assert insert([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]) == [[1, 2], [3, 10], [12, 16]]
    print("insert: OK")

    # Тест erase overlap
    assert erase_overlap_intervals([[1, 2], [2, 3], [3, 4], [1, 3]]) == 1
    assert erase_overlap_intervals([[1, 2], [1, 2], [1, 2]]) == 2
    print("erase_overlap_intervals: OK")

    # Тест meeting rooms
    assert can_attend_meetings([[0, 30], [5, 10], [15, 20]]) == False
    assert can_attend_meetings([[7, 10], [2, 4]]) == True
    print("can_attend_meetings: OK")

    # Тест meeting rooms II
    assert min_meeting_rooms([[0, 30], [5, 10], [15, 20]]) == 2
    assert min_meeting_rooms([[7, 10], [2, 4]]) == 1
    print("min_meeting_rooms: OK")

    # Тест interval intersection
    assert interval_intersection(
        [[0, 2], [5, 10], [13, 23], [24, 25]],
        [[1, 5], [8, 12], [15, 24], [25, 26]]
    ) == [[1, 2], [5, 5], [8, 10], [15, 23], [24, 24], [25, 25]]
    print("interval_intersection: OK")

    # Тест employee free time
    assert employee_free_time([[[1, 2], [5, 6]], [[1, 3]], [[4, 10]]]) == [[3, 4]]
    print("employee_free_time: OK")

    # Тест arrows
    assert find_min_arrow_shots([[10, 16], [2, 8], [1, 6], [7, 12]]) == 2
    print("find_min_arrow_shots: OK")

    # Тест summary ranges
    assert summary_ranges([0, 1, 2, 4, 5, 7]) == ["0->2", "4->5", "7"]
    assert summary_ranges([0, 2, 3, 4, 6, 8, 9]) == ["0", "2->4", "6", "8->9"]
    print("summary_ranges: OK")

    # Тест SummaryRanges class
    sr = SummaryRanges()
    sr.addNum(1)
    assert sr.getIntervals() == [[1, 1]]
    sr.addNum(3)
    assert sr.getIntervals() == [[1, 1], [3, 3]]
    sr.addNum(2)
    assert sr.getIntervals() == [[1, 3]]
    print("SummaryRanges: OK")

    print("\n" + "=" * 50)
    print("Все тесты пройдены!")
    print("=" * 50)

    # Демонстрация
    print("\n--- Демонстрация Merge Intervals ---")
    intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
    print(f"Интервалы: {intervals}")
    print(f"После объединения: {merge(intervals)}")

    print("\n--- Демонстрация Meeting Rooms II ---")
    meetings = [[0, 30], [5, 10], [15, 20]]
    print(f"Встречи: {meetings}")
    print(f"Минимум переговорок: {min_meeting_rooms(meetings)}")
