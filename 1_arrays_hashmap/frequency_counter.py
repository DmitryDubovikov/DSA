# Frequency Counter Pattern
# Паттерн подсчёта частоты — фундаментальная техника для работы с массивами и строками.
#
# ============================================================================
# ЧТО ТАКОЕ FREQUENCY COUNTER?
# ============================================================================
# Это использование HashMap (dict в Python) для подсчёта количества вхождений
# элементов. Позволяет свести сложность с O(n²) до O(n) во многих задачах.
#
# КОГДА ИСПОЛЬЗОВАТЬ:
# - Подсчёт вхождений символов/элементов
# - Проверка анаграмм
# - Поиск дубликатов
# - Сравнение частот между коллекциями
# - Задачи на "скользящее окно" с уникальными элементами
#
# ============================================================================

from collections import Counter, defaultdict


def frequency_counter(arr: list) -> dict:
    """
    Базовый подсчёт частоты элементов.

    Время: O(n) — один проход по массиву
    Память: O(k) — где k = количество уникальных элементов

    Это основа для многих алгоритмов!
    """
    freq = {}
    for item in arr:
        # Метод get возвращает 0, если ключа нет
        freq[item] = freq.get(item, 0) + 1
    return freq


def frequency_counter_pythonic(arr: list) -> dict:
    """
    То же самое, но с использованием Counter из collections.
    Counter — это подкласс dict, специально для подсчёта.
    """
    return dict(Counter(arr))


# ============================================================================
# КЛАССИЧЕСКИЕ ЗАДАЧИ С FREQUENCY COUNTER
# ============================================================================

# ----------------------------------------------------------------------------
# Задача 1: Valid Anagram (LeetCode 242)
# https://leetcode.com/problems/valid-anagram/
# Частота на интервью: ★★★ (очень часто — базовая задача на HashMap)
# ----------------------------------------------------------------------------

def is_anagram(s: str, t: str) -> bool:
    """
    Проверить, является ли строка t анаграммой строки s.

    Анаграмма — слово, составленное из тех же букв в другом порядке.
    Пример: "anagram" и "nagaram" — анаграммы.

    КЛЮЧЕВАЯ ИДЕЯ:
    Две строки — анаграммы, если у них одинаковые частоты всех символов.

    Время: O(n) — один проход по каждой строке
    Память: O(1) — максимум 26 букв (или 128 ASCII символов)
    """
    # Быстрая проверка: разная длина = точно не анаграммы
    if len(s) != len(t):
        return False

    # Подход 1: Два Counter и сравнение
    # return Counter(s) == Counter(t)

    # Подход 2: Один словарь с инкрементом/декрементом (эффективнее по памяти)
    count = {}

    # Увеличиваем счётчик для символов s
    for char in s:
        count[char] = count.get(char, 0) + 1

    # Уменьшаем счётчик для символов t
    for char in t:
        if char not in count:
            return False  # Символ из t отсутствует в s
        count[char] -= 1
        if count[char] == 0:
            del count[char]  # Удаляем, чтобы словарь был пустым в конце

    # Если словарь пуст — анаграммы!
    return len(count) == 0


# ----------------------------------------------------------------------------
# Задача 2: Group Anagrams (LeetCode 49)
# https://leetcode.com/problems/group-anagrams/
# Частота на интервью: ★★★ (очень часто — любимая задача FAANG)
# ----------------------------------------------------------------------------

def group_anagrams(strs: list[str]) -> list[list[str]]:
    """
    Сгруппировать строки по анаграммам.

    Пример:
    Input: ["eat", "tea", "tan", "ate", "nat", "bat"]
    Output: [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]

    КЛЮЧЕВАЯ ИДЕЯ:
    Все анаграммы имеют одинаковую "сигнатуру" — отсортированную строку
    или кортеж частот символов.

    Время: O(n * k * log(k)) — где n = кол-во строк, k = макс. длина строки
    Память: O(n * k)
    """
    # Группируем по отсортированной строке как ключу
    groups = defaultdict(list)

    for s in strs:
        # Сигнатура: отсортированные символы
        # "eat" -> "aet", "tea" -> "aet", "ate" -> "aet"
        key = tuple(sorted(s))
        groups[key].append(s)

    return list(groups.values())


def group_anagrams_optimal(strs: list[str]) -> list[list[str]]:
    """
    Оптимизированная версия: O(n * k) вместо O(n * k * log(k)).

    Вместо сортировки используем кортеж частот как ключ.
    """
    groups = defaultdict(list)

    for s in strs:
        # Создаём "сигнатуру" из частот букв
        # Для "eat": count[0]=1 (a), count[4]=1 (e), count[19]=1 (t)
        count = [0] * 26  # 26 букв алфавита
        for char in s:
            count[ord(char) - ord('a')] += 1

        # Кортеж можно использовать как ключ словаря
        groups[tuple(count)].append(s)

    return list(groups.values())


# ----------------------------------------------------------------------------
# Задача 3: Top K Frequent Elements (LeetCode 347)
# https://leetcode.com/problems/top-k-frequent-elements/
# Частота на интервью: ★★★ (очень часто — Amazon, Facebook, Google)
# ----------------------------------------------------------------------------

def top_k_frequent(nums: list[int], k: int) -> list[int]:
    """
    Найти k самых частых элементов.

    Пример:
    Input: nums = [1,1,1,2,2,3], k = 2
    Output: [1, 2]

    ПОДХОДЫ:
    1. Сортировка по частоте: O(n log n)
    2. Heap (куча): O(n log k) — лучше при k << n
    3. Bucket Sort: O(n) — оптимально!

    Здесь реализуем Bucket Sort подход.
    """
    # Шаг 1: Подсчёт частот — O(n)
    count = Counter(nums)

    # Шаг 2: Bucket Sort
    # Создаём "вёдра" по частоте. Индекс = частота, значение = список чисел
    # Максимальная частота = n (если все элементы одинаковые)
    n = len(nums)
    buckets = [[] for _ in range(n + 1)]

    for num, freq in count.items():
        buckets[freq].append(num)

    # Шаг 3: Собираем результат с конца (от наибольшей частоты)
    result = []
    for freq in range(n, 0, -1):
        for num in buckets[freq]:
            result.append(num)
            if len(result) == k:
                return result

    return result


def top_k_frequent_heap(nums: list[int], k: int) -> list[int]:
    """
    Альтернатива через Heap — O(n log k).
    Полезно, когда k << n.
    """
    import heapq

    count = Counter(nums)
    # nlargest использует heap под капотом
    return [num for num, freq in heapq.nlargest(k, count.items(), key=lambda x: x[1])]


# ----------------------------------------------------------------------------
# Задача 4: Contains Duplicate II (LeetCode 219)
# https://leetcode.com/problems/contains-duplicate-ii/
# Частота на интервью: ★★☆ (средне — часто как разминка)
# ----------------------------------------------------------------------------

def contains_nearby_duplicate(nums: list[int], k: int) -> bool:
    """
    Есть ли два одинаковых элемента на расстоянии не более k?

    Пример:
    Input: nums = [1,2,3,1], k = 3
    Output: True (nums[0] == nums[3], расстояние = 3)

    КЛЮЧЕВАЯ ИДЕЯ:
    Храним последний индекс каждого числа.
    При встрече числа проверяем расстояние до предыдущего вхождения.

    Время: O(n)
    Память: O(min(n, k)) — храним не более k+1 элементов
    """
    # Словарь: число -> последний индекс
    last_seen = {}

    for i, num in enumerate(nums):
        if num in last_seen:
            # Проверяем расстояние до предыдущего вхождения
            if i - last_seen[num] <= k:
                return True

        # Обновляем индекс (или добавляем новый)
        last_seen[num] = i

    return False


def contains_nearby_duplicate_sliding_window(nums: list[int], k: int) -> bool:
    """
    Альтернатива: скользящее окно размера k.

    Храним set из последних k элементов.
    Если новый элемент уже в set — дубликат найден!
    """
    window = set()

    for i, num in enumerate(nums):
        if num in window:
            return True

        window.add(num)

        # Удаляем элемент, который вышел за пределы окна
        if len(window) > k:
            window.remove(nums[i - k])

    return False


# ----------------------------------------------------------------------------
# Задача 5: First Unique Character (LeetCode 387)
# https://leetcode.com/problems/first-unique-character-in-a-string/
# Частота на интервью: ★★☆ (средне — популярна в Amazon, Bloomberg)
# ----------------------------------------------------------------------------

def first_uniq_char(s: str) -> int:
    """
    Найти индекс первого неповторяющегося символа.

    Пример:
    Input: s = "leetcode"
    Output: 0 (символ 'l' встречается один раз)

    Input: s = "loveleetcode"
    Output: 2 (символ 'v' — первый уникальный)

    Время: O(n) — два прохода
    Память: O(1) — максимум 26 символов
    """
    # Шаг 1: Подсчитываем частоты
    count = Counter(s)

    # Шаг 2: Находим первый символ с частотой 1
    for i, char in enumerate(s):
        if count[char] == 1:
            return i

    return -1  # Уникальных символов нет


def first_uniq_char_one_pass(s: str) -> int:
    """
    Альтернатива с одним проходом (но сложнее).

    Храним: символ -> (count, first_index)
    """
    # -1 означает "встретили больше одного раза"
    char_info = {}  # char -> first_index или -1

    for i, char in enumerate(s):
        if char not in char_info:
            char_info[char] = i  # Первое вхождение
        else:
            char_info[char] = -1  # Дубликат

    # Находим минимальный индекс среди уникальных
    result = float('inf')
    for char, idx in char_info.items():
        if idx != -1:
            result = min(result, idx)

    return result if result != float('inf') else -1


# ----------------------------------------------------------------------------
# Задача 6: Longest Consecutive Sequence (LeetCode 128)
# https://leetcode.com/problems/longest-consecutive-sequence/
# Частота на интервью: ★★★ (очень часто — Google, Amazon, Microsoft)
# ----------------------------------------------------------------------------

def longest_consecutive(nums: list[int]) -> int:
    """
    Найти длину самой длинной последовательности подряд идущих чисел.

    Пример:
    Input: nums = [100, 4, 200, 1, 3, 2]
    Output: 4 (последовательность [1, 2, 3, 4])

    ТРЕБОВАНИЕ: O(n) по времени!

    КЛЮЧЕВАЯ ИДЕЯ:
    1. Преобразуем массив в set для O(1) поиска
    2. Начинаем считать последовательность только с "начала" —
       числа, у которого нет предшественника (num - 1)
    3. Это гарантирует, что каждое число обрабатывается ровно один раз

    Время: O(n) — каждое число проверяется максимум дважды
    Память: O(n) — храним все числа в set
    """
    if not nums:
        return 0

    num_set = set(nums)
    max_length = 0

    for num in num_set:
        # Начинаем только с "начала" последовательности
        # Если num-1 есть в set, значит num — не начало
        if num - 1 not in num_set:
            # Это начало последовательности!
            current_num = num
            current_length = 1

            # Считаем длину последовательности
            while current_num + 1 in num_set:
                current_num += 1
                current_length += 1

            max_length = max(max_length, current_length)

    return max_length


# ----------------------------------------------------------------------------
# Задача 7: Subarray Sum Equals K (LeetCode 560)
# https://leetcode.com/problems/subarray-sum-equals-k/
# Частота на интервью: ★★★ (очень часто — Facebook, Google, Amazon)
# ----------------------------------------------------------------------------

def subarray_sum(nums: list[int], k: int) -> int:
    """
    Найти количество подмассивов с суммой k.

    Пример:
    Input: nums = [1, 1, 1], k = 2
    Output: 2 (подмассивы [1,1] начиная с индекса 0 и 1)

    КЛЮЧЕВАЯ ИДЕЯ: Prefix Sum + HashMap

    Если prefix_sum[j] - prefix_sum[i] = k, то сумма элементов
    от i+1 до j равна k.

    Переформулируем: prefix_sum[j] - k = prefix_sum[i]
    Для каждой позиции j ищем, сколько раз встречалась сумма (current_sum - k).

    Время: O(n)
    Память: O(n)
    """
    count = 0
    current_sum = 0
    # Словарь: prefix_sum -> сколько раз встречалась
    prefix_counts = {0: 1}  # Важно! Сумма 0 встречается 1 раз (пустой префикс)

    for num in nums:
        current_sum += num

        # Сколько раз встречалась сумма (current_sum - k)?
        # Каждое такое вхождение даёт подмассив с суммой k
        if current_sum - k in prefix_counts:
            count += prefix_counts[current_sum - k]

        # Обновляем счётчик текущей prefix sum
        prefix_counts[current_sum] = prefix_counts.get(current_sum, 0) + 1

    return count


# Tests
if __name__ == "__main__":
    # Тест базового frequency counter
    assert frequency_counter([1, 2, 2, 3, 3, 3]) == {1: 1, 2: 2, 3: 3}
    print("frequency_counter: OK")

    # Тест анаграмм
    assert is_anagram("anagram", "nagaram") == True
    assert is_anagram("rat", "car") == False
    assert is_anagram("", "") == True
    print("is_anagram: OK")

    # Тест группировки анаграмм
    groups = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    assert len(groups) == 3
    print("group_anagrams: OK")

    # Тест top k frequent
    assert set(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == {1, 2}
    assert top_k_frequent([1], 1) == [1]
    print("top_k_frequent: OK")

    # Тест contains duplicate
    assert contains_nearby_duplicate([1, 2, 3, 1], 3) == True
    assert contains_nearby_duplicate([1, 0, 1, 1], 1) == True
    assert contains_nearby_duplicate([1, 2, 3, 1, 2, 3], 2) == False
    print("contains_nearby_duplicate: OK")

    # Тест first unique character
    assert first_uniq_char("leetcode") == 0
    assert first_uniq_char("loveleetcode") == 2
    assert first_uniq_char("aabb") == -1
    print("first_uniq_char: OK")

    # Тест longest consecutive
    assert longest_consecutive([100, 4, 200, 1, 3, 2]) == 4
    assert longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
    assert longest_consecutive([]) == 0
    print("longest_consecutive: OK")

    # Тест subarray sum
    assert subarray_sum([1, 1, 1], 2) == 2
    assert subarray_sum([1, 2, 3], 3) == 2  # [1,2] и [3]
    print("subarray_sum: OK")

    print("\n" + "=" * 50)
    print("Все тесты пройдены!")
    print("=" * 50)

    # Демонстрация
    print("\n--- Демонстрация Frequency Counter ---")
    arr = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
    print(f"Массив: {arr}")
    print(f"Частоты: {frequency_counter(arr)}")

    print("\n--- Демонстрация Group Anagrams ---")
    words = ["eat", "tea", "tan", "ate", "nat", "bat"]
    print(f"Слова: {words}")
    print(f"Группы: {group_anagrams(words)}")
