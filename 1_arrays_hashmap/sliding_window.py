# Sliding Window Pattern
# Паттерн скользящего окна — один из важнейших для интервью!
#
# ============================================================================
# ЧТО ТАКОЕ SLIDING WINDOW?
# ============================================================================
# Техника для работы с непрерывными подмассивами/подстроками.
# Вместо пересчёта всего окна при сдвиге, обновляем только границы.
#
# ДВА ТИПА ОКОН:
# 1. Фиксированный размер — окно всегда одного размера k
# 2. Динамический размер — окно растёт/сжимается по условию
#
# КОГДА ИСПОЛЬЗОВАТЬ:
# - Поиск подмассива/подстроки с заданным свойством
# - Максимум/минимум в окне
# - Сумма/среднее в окне
# - Подсчёт уникальных элементов
#
# СЛОЖНОСТЬ:
# - Время: O(n) — каждый элемент добавляется и удаляется максимум 1 раз
# - Память: O(k) или O(1) в зависимости от задачи
#
# ============================================================================

from collections import defaultdict, Counter, deque


# ============================================================================
# ЗАДАЧИ С ДИНАМИЧЕСКИМ ОКНОМ
# ============================================================================

# ----------------------------------------------------------------------------
# Задача 1: Longest Substring Without Repeating Characters (LeetCode 3)
# https://leetcode.com/problems/longest-substring-without-repeating-characters/
# Частота на интервью: ★★★ (очень часто — топ-3 задача на Sliding Window)
# ----------------------------------------------------------------------------

def length_of_longest_substring(s: str) -> int:
    """
    Найти длину самой длинной подстроки без повторяющихся символов.

    Пример:
    Input: "abcabcbb"
    Output: 3 (подстрока "abc")

    КЛЮЧЕВАЯ ИДЕЯ:
    Расширяем окно вправо (right++).
    Если встретили дубликат — сжимаем слева (left++), пока дубликат не уйдёт.

    ВИЗУАЛИЗАЦИЯ:
    "abcabcbb"
     [a]       -> len=1, добавили 'a'
     [ab]      -> len=2, добавили 'b'
     [abc]     -> len=3, добавили 'c'
      [bca]    -> len=3, 'a' уже была, сдвинули left, добавили 'a'
       [cab]   -> len=3, 'b' уже была, сдвинули left, добавили 'b'
        ...

    Время: O(n) — каждый символ обрабатывается максимум 2 раза
    Память: O(min(n, m)) — где m = размер алфавита
    """
    # Set для хранения символов в текущем окне
    char_set = set()
    left = 0
    max_length = 0

    for right in range(len(s)):
        # Если символ уже в окне — сжимаем слева
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1

        # Добавляем новый символ
        char_set.add(s[right])

        # Обновляем максимум
        max_length = max(max_length, right - left + 1)

    return max_length


def length_of_longest_substring_optimized(s: str) -> int:
    """
    Оптимизированная версия: вместо постепенного сжатия окна,
    сразу прыгаем left к позиции после предыдущего вхождения символа.

    Используем dict: символ -> последний индекс
    """
    char_index = {}  # символ -> последний индекс
    left = 0
    max_length = 0

    for right, char in enumerate(s):
        # Если символ уже встречался И его индекс >= left
        # (т.е. он в текущем окне)
        if char in char_index and char_index[char] >= left:
            # Прыгаем left сразу за предыдущее вхождение
            left = char_index[char] + 1

        char_index[char] = right
        max_length = max(max_length, right - left + 1)

    return max_length


# ----------------------------------------------------------------------------
# Задача 2: Minimum Window Substring (LeetCode 76) - HARD!
# https://leetcode.com/problems/minimum-window-substring/
# Частота на интервью: ★★★ (очень часто — Facebook, Amazon, Google)
# ----------------------------------------------------------------------------

def min_window(s: str, t: str) -> str:
    """
    Найти минимальную подстроку s, содержащую все символы t.

    Пример:
    Input: s = "ADOBECODEBANC", t = "ABC"
    Output: "BANC"

    КЛЮЧЕВАЯ ИДЕЯ:
    1. Расширяем окно вправо, пока не соберём все символы из t
    2. Сжимаем слева, пока окно валидно, обновляя минимум
    3. Повторяем

    Время: O(|s| + |t|)
    Память: O(|s| + |t|)
    """
    if not s or not t:
        return ""

    # Частоты символов, которые нужно найти
    need = Counter(t)
    # Частоты символов в текущем окне
    have = defaultdict(int)

    # Сколько уникальных символов нужно собрать
    required = len(need)
    # Сколько уникальных символов уже собрали в нужном количестве
    formed = 0

    left = 0
    min_len = float('inf')
    result = ""

    for right in range(len(s)):
        char = s[right]
        have[char] += 1

        # Проверяем: достигли ли нужного количества для этого символа?
        if char in need and have[char] == need[char]:
            formed += 1

        # Пытаемся сжать окно слева
        while formed == required:
            # Обновляем результат, если нашли меньшее окно
            window_len = right - left + 1
            if window_len < min_len:
                min_len = window_len
                result = s[left:right + 1]

            # Убираем левый символ
            left_char = s[left]
            have[left_char] -= 1

            # Проверяем: не потеряли ли нужный символ?
            if left_char in need and have[left_char] < need[left_char]:
                formed -= 1

            left += 1

    return result


# ----------------------------------------------------------------------------
# Задача 3: Longest Repeating Character Replacement (LeetCode 424)
# https://leetcode.com/problems/longest-repeating-character-replacement/
# Частота на интервью: ★★☆ (средне — Google, хитрый трюк с max_freq)
# ----------------------------------------------------------------------------

def character_replacement(s: str, k: int) -> int:
    """
    Можно заменить не более k символов. Найти длину самой длинной
    подстроки из одинаковых символов после замен.

    Пример:
    Input: s = "AABABBA", k = 1
    Output: 4 (заменяем один B -> A, получаем "AAAA")

    КЛЮЧЕВАЯ ИДЕЯ:
    В окне длины len нужно заменить (len - max_freq) символов.
    Если (len - max_freq) <= k, окно валидно.

    Трюк: не уменьшаем max_freq при сжатии окна!
    Нам нужен максимум, а не точное значение.

    Время: O(n)
    Память: O(26) = O(1)
    """
    count = {}
    left = 0
    max_freq = 0  # Частота самого частого символа в окне
    max_length = 0

    for right in range(len(s)):
        char = s[right]
        count[char] = count.get(char, 0) + 1
        max_freq = max(max_freq, count[char])

        # Размер окна = right - left + 1
        # Символов для замены = размер окна - max_freq
        # Если нужно заменить больше k, сжимаем окно
        while (right - left + 1) - max_freq > k:
            count[s[left]] -= 1
            left += 1
            # ВАЖНО: max_freq НЕ уменьшаем! Это оптимизация.

        max_length = max(max_length, right - left + 1)

    return max_length


# ----------------------------------------------------------------------------
# Задача 4: Permutation in String (LeetCode 567)
# https://leetcode.com/problems/permutation-in-string/
# Частота на интервью: ★★★ (очень часто — Microsoft, Amazon)
# ----------------------------------------------------------------------------

def check_inclusion(s1: str, s2: str) -> bool:
    """
    Проверить, содержит ли s2 перестановку s1 как подстроку.

    Пример:
    Input: s1 = "ab", s2 = "eidbaooo"
    Output: True (s2 содержит "ba" — перестановку "ab")

    КЛЮЧЕВАЯ ИДЕЯ:
    Ищем подстроку s2 длины len(s1) с такими же частотами символов.
    Это задача на скользящее окно ФИКСИРОВАННОГО размера.

    Время: O(n)
    Память: O(1) — максимум 26 символов
    """
    if len(s1) > len(s2):
        return False

    # Частоты символов s1 (что ищем)
    s1_count = Counter(s1)
    # Частоты символов в текущем окне s2
    window_count = Counter(s2[:len(s1)])

    if s1_count == window_count:
        return True

    # Скользим окном
    for i in range(len(s1), len(s2)):
        # Добавляем новый символ справа
        window_count[s2[i]] += 1

        # Удаляем символ слева
        left_char = s2[i - len(s1)]
        window_count[left_char] -= 1
        if window_count[left_char] == 0:
            del window_count[left_char]

        if s1_count == window_count:
            return True

    return False


def check_inclusion_optimized(s1: str, s2: str) -> bool:
    """
    Оптимизированная версия: вместо сравнения словарей O(26),
    отслеживаем количество "совпадающих" символов.
    """
    if len(s1) > len(s2):
        return False

    s1_count = [0] * 26
    window_count = [0] * 26

    for char in s1:
        s1_count[ord(char) - ord('a')] += 1

    # Сколько позиций совпадают между s1_count и window_count
    matches = 0

    for i in range(len(s2)):
        # Добавляем символ справа
        idx = ord(s2[i]) - ord('a')
        window_count[idx] += 1

        if window_count[idx] == s1_count[idx]:
            matches += 1
        elif window_count[idx] == s1_count[idx] + 1:
            matches -= 1

        # Удаляем символ слева (если окно > len(s1))
        if i >= len(s1):
            left_idx = ord(s2[i - len(s1)]) - ord('a')

            if window_count[left_idx] == s1_count[left_idx]:
                matches -= 1
            elif window_count[left_idx] == s1_count[left_idx] + 1:
                matches += 1

            window_count[left_idx] -= 1

        if matches == 26:
            return True

    return False


# ============================================================================
# ЗАДАЧИ С ФИКСИРОВАННЫМ ОКНОМ
# ============================================================================

# ----------------------------------------------------------------------------
# Задача 5: Maximum Average Subarray I (LeetCode 643)
# https://leetcode.com/problems/maximum-average-subarray-i/
# Частота на интервью: ★☆☆ (редко — но хороша для понимания паттерна)
# ----------------------------------------------------------------------------

def find_max_average(nums: list[int], k: int) -> float:
    """
    Найти подмассив длины k с максимальным средним.

    Пример:
    Input: nums = [1,12,-5,-6,50,3], k = 4
    Output: 12.75 (подмассив [12,-5,-6,50])

    КЛЮЧЕВАЯ ИДЕЯ:
    Классическое скользящее окно фиксированного размера.
    При сдвиге: вычитаем левый элемент, добавляем правый.

    Время: O(n)
    Память: O(1)
    """
    # Сумма первого окна
    window_sum = sum(nums[:k])
    max_sum = window_sum

    # Скользим окном
    for i in range(k, len(nums)):
        # Добавляем новый элемент, убираем старый
        window_sum += nums[i] - nums[i - k]
        max_sum = max(max_sum, window_sum)

    return max_sum / k


# ----------------------------------------------------------------------------
# Задача 6: Sliding Window Maximum (LeetCode 239) - HARD!
# https://leetcode.com/problems/sliding-window-maximum/
# Частота на интервью: ★★★ (очень часто — Amazon, Google, Monotonic Deque!)
# ----------------------------------------------------------------------------

def max_sliding_window(nums: list[int], k: int) -> list[int]:
    """
    Для каждой позиции окна размера k найти максимум.

    Пример:
    Input: nums = [1,3,-1,-3,5,3,6,7], k = 3
    Output: [3,3,5,5,6,7]

    Объяснение:
    [1  3  -1] -3  5  3  6  7  -> max = 3
     1 [3  -1  -3] 5  3  6  7  -> max = 3
     1  3 [-1  -3  5] 3  6  7  -> max = 5
     ...

    КЛЮЧЕВАЯ ИДЕЯ: Monotonic Deque (монотонная очередь)

    Храним индексы в deque так, чтобы соответствующие значения
    были в убывающем порядке. Голова deque — всегда максимум!

    Почему это работает:
    - Если nums[i] >= nums[j] и i > j, то nums[j] никогда не будет
      максимумом — он выйдет из окна раньше, чем nums[i]
    - Поэтому можем удалять такие элементы

    Время: O(n) — каждый элемент добавляется и удаляется максимум 1 раз
    Память: O(k)
    """
    if not nums:
        return []

    result = []
    dq = deque()  # Храним ИНДЕКСЫ, не значения!

    for i in range(len(nums)):
        # Удаляем индексы, которые вышли за пределы окна
        while dq and dq[0] <= i - k:
            dq.popleft()

        # Удаляем все элементы меньше текущего с конца
        # (они никогда не будут максимумом)
        while dq and nums[dq[-1]] < nums[i]:
            dq.pop()

        dq.append(i)

        # Начинаем записывать результат после формирования первого окна
        if i >= k - 1:
            result.append(nums[dq[0]])

    return result


# ----------------------------------------------------------------------------
# Задача 7: Minimum Size Subarray Sum (LeetCode 209)
# https://leetcode.com/problems/minimum-size-subarray-sum/
# Частота на интервью: ★★☆ (средне — Facebook, Goldman Sachs)
# ----------------------------------------------------------------------------

def min_sub_array_len(target: int, nums: list[int]) -> int:
    """
    Найти минимальную длину подмассива с суммой >= target.

    Пример:
    Input: target = 7, nums = [2,3,1,2,4,3]
    Output: 2 (подмассив [4,3] имеет сумму 7)

    КЛЮЧЕВАЯ ИДЕЯ:
    Расширяем окно, пока сумма < target.
    Сжимаем окно, пока сумма >= target, обновляя минимум.

    Время: O(n)
    Память: O(1)
    """
    left = 0
    current_sum = 0
    min_length = float('inf')

    for right in range(len(nums)):
        current_sum += nums[right]

        # Пока сумма достаточна — пробуем сжать
        while current_sum >= target:
            min_length = min(min_length, right - left + 1)
            current_sum -= nums[left]
            left += 1

    return min_length if min_length != float('inf') else 0


# ----------------------------------------------------------------------------
# Задача 8: Fruit Into Baskets (LeetCode 904)
# https://leetcode.com/problems/fruit-into-baskets/
# Частота на интервью: ★★☆ (средне — Google, вариация "at most K distinct")
# ----------------------------------------------------------------------------

def total_fruit(fruits: list[int]) -> int:
    """
    Собрать максимум фруктов, используя только 2 корзины.
    В каждую корзину можно класть только один тип фруктов.

    По сути: найти самый длинный подмассив с не более чем 2 уникальными значениями.

    Пример:
    Input: fruits = [1,2,1,2,3]
    Output: 4 (подмассив [1,2,1,2])

    КЛЮЧЕВАЯ ИДЕЯ:
    Скользящее окно с HashMap для подсчёта типов.
    Если типов > 2, сжимаем окно.

    Время: O(n)
    Память: O(1) — максимум 3 типа в HashMap
    """
    count = {}  # тип фрукта -> количество в окне
    left = 0
    max_fruits = 0

    for right in range(len(fruits)):
        fruit = fruits[right]
        count[fruit] = count.get(fruit, 0) + 1

        # Если больше 2 типов — сжимаем
        while len(count) > 2:
            left_fruit = fruits[left]
            count[left_fruit] -= 1
            if count[left_fruit] == 0:
                del count[left_fruit]
            left += 1

        max_fruits = max(max_fruits, right - left + 1)

    return max_fruits


# ============================================================================
# ОБОБЩЁННЫЙ ШАБЛОН SLIDING WINDOW
# ============================================================================

def sliding_window_template(s: str) -> int:
    """
    Общий шаблон для задач со скользящим окном.

    Этот код — НЕ решение конкретной задачи, а паттерн!
    """
    from collections import defaultdict

    window = defaultdict(int)  # или set(), или другая структура
    left = 0
    result = 0  # или float('inf') для минимума

    for right in range(len(s)):
        # 1. Расширяем окно: добавляем элемент справа
        char = s[right]
        window[char] += 1

        # 2. Сжимаем окно при необходимости
        while "условие для сжатия":
            # Убираем элемент слева
            left_char = s[left]
            window[left_char] -= 1
            if window[left_char] == 0:
                del window[left_char]
            left += 1

        # 3. Обновляем результат
        result = max(result, right - left + 1)

    return result


# Tests
if __name__ == "__main__":
    # Тест longest substring
    assert length_of_longest_substring("abcabcbb") == 3
    assert length_of_longest_substring("bbbbb") == 1
    assert length_of_longest_substring("pwwkew") == 3
    assert length_of_longest_substring("") == 0
    print("length_of_longest_substring: OK")

    # Тест оптимизированной версии
    assert length_of_longest_substring_optimized("abcabcbb") == 3
    print("length_of_longest_substring_optimized: OK")

    # Тест minimum window
    assert min_window("ADOBECODEBANC", "ABC") == "BANC"
    assert min_window("a", "a") == "a"
    assert min_window("a", "aa") == ""
    print("min_window: OK")

    # Тест character replacement
    assert character_replacement("ABAB", 2) == 4
    assert character_replacement("AABABBA", 1) == 4
    print("character_replacement: OK")

    # Тест permutation in string
    assert check_inclusion("ab", "eidbaooo") == True
    assert check_inclusion("ab", "eidboaoo") == False
    print("check_inclusion: OK")

    # Тест max average
    assert abs(find_max_average([1, 12, -5, -6, 50, 3], 4) - 12.75) < 0.001
    print("find_max_average: OK")

    # Тест sliding window maximum
    assert max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    assert max_sliding_window([1], 1) == [1]
    print("max_sliding_window: OK")

    # Тест minimum subarray sum
    assert min_sub_array_len(7, [2, 3, 1, 2, 4, 3]) == 2
    assert min_sub_array_len(4, [1, 4, 4]) == 1
    assert min_sub_array_len(11, [1, 1, 1, 1, 1, 1, 1, 1]) == 0
    print("min_sub_array_len: OK")

    # Тест fruit into baskets
    assert total_fruit([1, 2, 1]) == 3
    assert total_fruit([0, 1, 2, 2]) == 3
    assert total_fruit([1, 2, 3, 2, 2]) == 4
    print("total_fruit: OK")

    print("\n" + "=" * 50)
    print("Все тесты пройдены!")
    print("=" * 50)

    # Демонстрация
    print("\n--- Демонстрация Sliding Window ---")
    s = "abcabcbb"
    print(f"Строка: '{s}'")
    print(f"Самая длинная подстрока без повторений: {length_of_longest_substring(s)}")

    print("\n--- Демонстрация Sliding Window Maximum ---")
    nums = [1, 3, -1, -3, 5, 3, 6, 7]
    k = 3
    print(f"Массив: {nums}, k = {k}")
    print(f"Максимумы в окнах: {max_sliding_window(nums, k)}")
