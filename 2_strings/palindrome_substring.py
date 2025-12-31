# Palindrome / Substring Problems
# https://leetcode.com/problems/longest-palindromic-substring/
#
# ============================================================================
# ПАЛИНДРОМЫ — ОБЗОР ТЕМЫ
# ============================================================================
# Палиндром — строка, которая читается одинаково слева направо и справа налево.
# Примеры: "aba", "abba", "racecar", "а роза упала на лапу азора"
#
# ОСНОВНЫЕ ЗАДАЧИ НА ПАЛИНДРОМЫ:
# 1. Проверка палиндрома — O(n)
# 2. Самая длинная палиндромная подстрока — O(n²) или O(n) с Манакером
# 3. Палиндромные подпоследовательности — O(n²) DP
# 4. Разбиение на минимум палиндромов — O(n²) DP
#
# ============================================================================


# ============================================================================
# БАЗОВЫЕ ФУНКЦИИ
# ============================================================================

# ----------------------------------------------------------------------------
# Задача: Valid Palindrome (LeetCode 125)
# https://leetcode.com/problems/valid-palindrome/
# Частота на интервью: ★★★ (очень часто — базовая задача)
# ----------------------------------------------------------------------------

def is_palindrome(s: str) -> bool:
    """
    Проверить, является ли строка палиндромом.
    Учитываем только буквы и цифры, игнорируем регистр.

    Пример:
    "A man, a plan, a canal: Panama" -> True
    "race a car" -> False

    ПОДХОД: Два указателя (left, right), сходящиеся к центру

    Время: O(n)
    Память: O(1)
    """
    left = 0
    right = len(s) - 1

    while left < right:
        # Пропускаем не-буквенные символы слева
        while left < right and not s[left].isalnum():
            left += 1

        # Пропускаем не-буквенные символы справа
        while left < right and not s[right].isalnum():
            right -= 1

        # Сравниваем (без учёта регистра)
        if s[left].lower() != s[right].lower():
            return False

        left += 1
        right -= 1

    return True


def is_palindrome_simple(s: str) -> bool:
    """
    Простая проверка палиндрома (без учёта пробелов и регистра).

    Более питонический, но менее эффективный по памяти.
    """
    # Оставляем только буквы и цифры, приводим к нижнему регистру
    cleaned = ''.join(c.lower() for c in s if c.isalnum())
    return cleaned == cleaned[::-1]


# ============================================================================
# САМАЯ ДЛИННАЯ ПАЛИНДРОМНАЯ ПОДСТРОКА
# ============================================================================

# ----------------------------------------------------------------------------
# Задача: Longest Palindromic Substring (LeetCode 5)
# https://leetcode.com/problems/longest-palindromic-substring/
# Частота на интервью: ★★★ (ОЧЕНЬ ЧАСТО — топ-10 задач на интервью!)
# Встречается практически везде: Google, Amazon, Facebook, Microsoft, Apple
# ----------------------------------------------------------------------------

def longest_palindrome(s: str) -> str:
    """
    Найти самую длинную палиндромную подстроку.

    Пример:
    "babad" -> "bab" или "aba" (оба верны)
    "cbbd"  -> "bb"

    ПОДХОД: Расширение от центра (Expand Around Center)

    КЛЮЧЕВАЯ ИДЕЯ:
    Палиндром симметричен относительно центра. Перебираем все возможные центры
    и расширяемся влево и вправо, пока символы совпадают.

    ВАЖНО: Центр может быть:
    - Одним символом (для палиндромов нечётной длины: "aba")
    - Между двумя символами (для палиндромов чётной длины: "abba")

    Время: O(n²) — для каждого из 2n-1 центров расширяемся до O(n)
    Память: O(1) — только указатели
    """
    if not s:
        return ""

    def expand_around_center(left: int, right: int) -> str:
        """
        Расширяемся от центра, пока символы совпадают.
        Возвращаем найденный палиндром.
        """
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        # После выхода из цикла left и right указывают на позиции ЗА палиндромом
        return s[left + 1:right]

    result = ""

    for i in range(len(s)):
        # Палиндром нечётной длины (центр — один символ)
        odd_palindrome = expand_around_center(i, i)
        if len(odd_palindrome) > len(result):
            result = odd_palindrome

        # Палиндром чётной длины (центр — между s[i] и s[i+1])
        even_palindrome = expand_around_center(i, i + 1)
        if len(even_palindrome) > len(result):
            result = even_palindrome

    return result


def longest_palindrome_dp(s: str) -> str:
    """
    Альтернативное решение через динамическое программирование.

    dp[i][j] = True, если s[i:j+1] — палиндром

    Переходы:
    - dp[i][i] = True (один символ — всегда палиндром)
    - dp[i][i+1] = (s[i] == s[i+1]) (два символа)
    - dp[i][j] = (s[i] == s[j]) and dp[i+1][j-1] (общий случай)

    Время: O(n²)
    Память: O(n²) — таблица DP
    """
    if not s:
        return ""

    n = len(s)
    dp = [[False] * n for _ in range(n)]

    start = 0  # Начало самого длинного палиндрома
    max_len = 1  # Длина самого длинного палиндрома

    # Базовый случай: все подстроки длины 1 — палиндромы
    for i in range(n):
        dp[i][i] = True

    # Подстроки длины 2
    for i in range(n - 1):
        if s[i] == s[i + 1]:
            dp[i][i + 1] = True
            start = i
            max_len = 2

    # Подстроки длины 3 и более
    # Важно: перебираем по ДЛИНЕ, чтобы dp[i+1][j-1] уже было вычислено
    for length in range(3, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1  # Конец подстроки

            # s[i:j+1] — палиндром, если края равны и середина — палиндром
            if s[i] == s[j] and dp[i + 1][j - 1]:
                dp[i][j] = True
                start = i
                max_len = length

    return s[start:start + max_len]


# ----------------------------------------------------------------------------
# Алгоритм Манакера — O(n) для самого длинного палиндрома
# Частота на интервью: ★☆☆ (редко — обычно достаточно O(n²))
# Но знание алгоритма показывает глубокое понимание темы!
# ----------------------------------------------------------------------------

def longest_palindrome_manacher(s: str) -> str:
    """
    Алгоритм Манакера — находит самый длинный палиндром за O(n).

    ИДЕЯ:
    1. Вставляем разделители между символами: "abc" -> "#a#b#c#"
       Это унифицирует чётные и нечётные палиндромы
    2. p[i] = радиус палиндрома с центром i
    3. Используем ранее найденные палиндромы для ускорения

    Время: O(n)
    Память: O(n)
    """
    if not s:
        return ""

    # Вставляем разделители: "abc" -> "^#a#b#c#$"
    # ^ и $ — граничные символы для избежания проверок границ
    t = '^#' + '#'.join(s) + '#$'
    n = len(t)
    p = [0] * n  # p[i] = радиус палиндрома с центром i

    center = 0  # Центр текущего "правого" палиндрома
    right = 0   # Правая граница текущего палиндрома

    for i in range(1, n - 1):
        # Зеркальная позиция относительно center
        mirror = 2 * center - i

        # Если i внутри текущего палиндрома, используем информацию о зеркале
        if i < right:
            p[i] = min(right - i, p[mirror])

        # Расширяем палиндром с центром i
        while t[i + p[i] + 1] == t[i - p[i] - 1]:
            p[i] += 1

        # Обновляем center и right, если расширились за границу
        if i + p[i] > right:
            center = i
            right = i + p[i]

    # Находим максимум в p
    max_len = max(p)
    center_idx = p.index(max_len)

    # Извлекаем палиндром (убираем разделители)
    start = (center_idx - max_len) // 2
    return s[start:start + max_len]


# ============================================================================
# СВЯЗАННЫЕ ЗАДАЧИ
# ============================================================================

# ----------------------------------------------------------------------------
# Задача: Valid Palindrome II (LeetCode 680)
# https://leetcode.com/problems/valid-palindrome-ii/
# Частота на интервью: ★★★ (очень часто — Facebook, Microsoft)
# ----------------------------------------------------------------------------

def valid_palindrome_ii(s: str) -> bool:
    """
    Можно ли сделать строку палиндромом, удалив не более одного символа?

    Пример:
    "aba"   -> True (уже палиндром)
    "abca"  -> True (удаляем 'c')
    "abc"   -> False

    ИДЕЯ:
    Используем два указателя. При несовпадении пробуем удалить
    либо левый, либо правый символ.

    Время: O(n)
    Память: O(1)
    """
    def is_palindrome_range(left: int, right: int) -> bool:
        """Проверяет, является ли s[left:right+1] палиндромом."""
        while left < right:
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        return True

    left = 0
    right = len(s) - 1

    while left < right:
        if s[left] != s[right]:
            # Пробуем удалить левый или правый символ
            return (is_palindrome_range(left + 1, right) or
                    is_palindrome_range(left, right - 1))
        left += 1
        right -= 1

    return True


# ----------------------------------------------------------------------------
# Задача: Palindromic Substrings (LeetCode 647)
# https://leetcode.com/problems/palindromic-substrings/
# Частота на интервью: ★★★ (часто — Amazon, Google)
# ----------------------------------------------------------------------------

def count_substrings(s: str) -> int:
    """
    Подсчитать количество палиндромных подстрок.

    Пример:
    "abc" -> 3 (каждый символ — палиндром)
    "aaa" -> 6 ("a" x3, "aa" x2, "aaa" x1)

    ПОДХОД: Расширение от центра (как в longest_palindrome)

    Время: O(n²)
    Память: O(1)
    """
    count = 0

    def count_palindromes(left: int, right: int) -> int:
        """Считаем палиндромы, расширяясь от центра."""
        cnt = 0
        while left >= 0 and right < len(s) and s[left] == s[right]:
            cnt += 1
            left -= 1
            right += 1
        return cnt

    for i in range(len(s)):
        # Палиндромы нечётной длины
        count += count_palindromes(i, i)
        # Палиндромы чётной длины
        count += count_palindromes(i, i + 1)

    return count


# ----------------------------------------------------------------------------
# Задача: Longest Palindromic Subsequence (LeetCode 516)
# https://leetcode.com/problems/longest-palindromic-subsequence/
# Частота на интервью: ★★☆ (средне — Amazon, Google)
# ВАЖНО: Подпоследовательность, НЕ подстрока!
# ----------------------------------------------------------------------------

def longest_palindrome_subseq(s: str) -> int:
    """
    Найти длину самой длинной палиндромной ПОДПОСЛЕДОВАТЕЛЬНОСТИ.

    ОТЛИЧИЕ от подстроки: элементы не обязаны идти подряд!

    Пример:
    "bbbab" -> 4 ("bbbb")
    "cbbd"  -> 2 ("bb")

    ПОДХОД: Динамическое программирование

    dp[i][j] = длина самой длинной палиндромной подпоследовательности в s[i:j+1]

    Переходы:
    - Если s[i] == s[j]: dp[i][j] = dp[i+1][j-1] + 2
    - Иначе: dp[i][j] = max(dp[i+1][j], dp[i][j-1])

    Время: O(n²)
    Память: O(n²), можно оптимизировать до O(n)
    """
    n = len(s)
    if n == 0:
        return 0

    # dp[i][j] = длина LPS в s[i:j+1]
    dp = [[0] * n for _ in range(n)]

    # Базовый случай: один символ — палиндром длины 1
    for i in range(n):
        dp[i][i] = 1

    # Заполняем по диагоналям (по длине подстроки)
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1

            if s[i] == s[j]:
                # Крайние символы совпадают — добавляем их к подпоследовательности
                dp[i][j] = dp[i + 1][j - 1] + 2
            else:
                # Берём лучший результат без одного из крайних
                dp[i][j] = max(dp[i + 1][j], dp[i][j - 1])

    return dp[0][n - 1]


def longest_palindrome_subseq_optimized(s: str) -> int:
    """
    Оптимизированная версия с O(n) памяти.

    Используем только две строки DP вместо всей таблицы.
    """
    n = len(s)
    if n == 0:
        return 0

    # Текущая и предыдущая строки DP
    dp = [1] * n  # dp[j] = dp[i][j] для текущего i
    prev = [0] * n

    for i in range(n - 2, -1, -1):
        # Сохраняем текущую строку как предыдущую
        prev, dp = dp, prev
        dp[i] = 1  # Один символ

        for j in range(i + 1, n):
            if s[i] == s[j]:
                dp[j] = prev[j - 1] + 2
            else:
                dp[j] = max(prev[j], dp[j - 1])

    return dp[n - 1]


# ----------------------------------------------------------------------------
# Задача: Palindrome Partitioning (LeetCode 131)
# https://leetcode.com/problems/palindrome-partitioning/
# Частота на интервью: ★★☆ (средне — Google, Amazon)
# ----------------------------------------------------------------------------

def partition(s: str) -> list[list[str]]:
    """
    Найти все возможные разбиения строки на палиндромы.

    Пример:
    "aab" -> [["a","a","b"], ["aa","b"]]

    ПОДХОД: Backtracking

    Время: O(n * 2^n) — в худшем случае 2^n разбиений, проверка палиндрома O(n)
    Память: O(n) — глубина рекурсии
    """
    result = []

    def is_palindrome(start: int, end: int) -> bool:
        """Проверка палиндрома s[start:end+1]."""
        while start < end:
            if s[start] != s[end]:
                return False
            start += 1
            end -= 1
        return True

    def backtrack(start: int, current: list[str]):
        """Перебор с возвратом."""
        if start == len(s):
            result.append(current[:])  # Копируем текущий путь
            return

        for end in range(start, len(s)):
            if is_palindrome(start, end):
                current.append(s[start:end + 1])
                backtrack(end + 1, current)
                current.pop()  # Backtrack

    backtrack(0, [])
    return result


# ----------------------------------------------------------------------------
# Задача: Palindrome Partitioning II (LeetCode 132)
# https://leetcode.com/problems/palindrome-partitioning-ii/
# Частота на интервью: ★★☆ (средне — HARD задача)
# ----------------------------------------------------------------------------

def min_cut(s: str) -> int:
    """
    Минимальное количество разрезов для разбиения на палиндромы.

    Пример:
    "aab" -> 1 (разбиение: "aa", "b")
    "a" -> 0 (уже палиндром)
    "ab" -> 1 (разбиение: "a", "b")

    ПОДХОД: DP с предвычислением палиндромов

    1. is_palindrome[i][j] = True если s[i:j+1] — палиндром
    2. dp[i] = минимум разрезов для s[0:i+1]

    Время: O(n²)
    Память: O(n²)
    """
    n = len(s)
    if n <= 1:
        return 0

    # Предвычисляем все палиндромы
    is_palindrome = [[False] * n for _ in range(n)]

    for i in range(n):
        is_palindrome[i][i] = True

    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if length == 2:
                is_palindrome[i][j] = (s[i] == s[j])
            else:
                is_palindrome[i][j] = (s[i] == s[j]) and is_palindrome[i + 1][j - 1]

    # dp[i] = минимум разрезов для s[0:i+1]
    dp = [0] * n
    for i in range(n):
        if is_palindrome[0][i]:
            dp[i] = 0  # Вся подстрока — палиндром
        else:
            dp[i] = i  # Худший случай: разрезаем после каждого символа
            for j in range(i):
                if is_palindrome[j + 1][i]:
                    dp[i] = min(dp[i], dp[j] + 1)

    return dp[n - 1]


# ============================================================================
# ШПАРГАЛКА ПО ПАЛИНДРОМАМ
# ============================================================================
#
# 1. ПРОВЕРКА ПАЛИНДРОМА:
#    - Два указателя: left и right
#    - Сравниваем и сдвигаем к центру
#    - O(n) время, O(1) память
#
# 2. САМАЯ ДЛИННАЯ ПАЛИНДРОМНАЯ ПОДСТРОКА:
#    - Expand Around Center — O(n²), O(1) память
#    - DP — O(n²), O(n²) память
#    - Манакер — O(n), O(n) память (редко нужен)
#
# 3. САМАЯ ДЛИННАЯ ПАЛИНДРОМНАЯ ПОДПОСЛЕДОВАТЕЛЬНОСТЬ:
#    - DP: dp[i][j] = длина LPS в s[i:j+1]
#    - Если s[i]==s[j]: dp[i][j] = dp[i+1][j-1] + 2
#    - Иначе: dp[i][j] = max(dp[i+1][j], dp[i][j-1])
#
# 4. РАЗБИЕНИЕ НА ПАЛИНДРОМЫ:
#    - Все разбиения: Backtracking
#    - Минимум разрезов: DP
#
# 5. ПОЛЕЗНЫЕ ТРЮКИ:
#    - Палиндром нечётной длины: центр = один символ
#    - Палиндром чётной длины: центр = между символами
#    - Всего центров: 2n - 1
#
# ============================================================================


# Tests
if __name__ == "__main__":
    # Тесты is_palindrome
    assert is_palindrome("A man, a plan, a canal: Panama") == True
    assert is_palindrome("race a car") == False
    assert is_palindrome(" ") == True
    assert is_palindrome("") == True
    print("is_palindrome: OK")

    # Тесты longest_palindrome
    result = longest_palindrome("babad")
    assert result in ["bab", "aba"]
    assert longest_palindrome("cbbd") == "bb"
    assert longest_palindrome("a") == "a"
    assert longest_palindrome("") == ""
    print("longest_palindrome: OK")

    # Тесты longest_palindrome_dp
    result_dp = longest_palindrome_dp("babad")
    assert result_dp in ["bab", "aba"]
    assert longest_palindrome_dp("cbbd") == "bb"
    print("longest_palindrome_dp: OK")

    # Тесты longest_palindrome_manacher
    result_manacher = longest_palindrome_manacher("babad")
    assert result_manacher in ["bab", "aba"]
    assert longest_palindrome_manacher("cbbd") == "bb"
    print("longest_palindrome_manacher: OK")

    # Тесты valid_palindrome_ii
    assert valid_palindrome_ii("aba") == True
    assert valid_palindrome_ii("abca") == True
    assert valid_palindrome_ii("abc") == False
    print("valid_palindrome_ii: OK")

    # Тесты count_substrings
    assert count_substrings("abc") == 3
    assert count_substrings("aaa") == 6
    print("count_substrings: OK")

    # Тесты longest_palindrome_subseq
    assert longest_palindrome_subseq("bbbab") == 4
    assert longest_palindrome_subseq("cbbd") == 2
    print("longest_palindrome_subseq: OK")

    # Тесты partition
    result_part = partition("aab")
    assert sorted([sorted(p) for p in result_part]) == sorted([["a", "a", "b"], ["aa", "b"]])
    print("partition: OK")

    # Тесты min_cut
    assert min_cut("aab") == 1
    assert min_cut("a") == 0
    assert min_cut("ab") == 1
    print("min_cut: OK")

    print("\n" + "=" * 50)
    print("Все тесты пройдены!")
    print("=" * 50)

    # Демонстрация
    print("\n--- Демонстрация Longest Palindrome ---")
    test_strings = ["babad", "cbbd", "racecar", "bananas"]
    for s in test_strings:
        print(f'"{s}" -> "{longest_palindrome(s)}"')

    print("\n--- Демонстрация Palindromic Substrings Count ---")
    for s in ["abc", "aaa", "aba"]:
        print(f'"{s}" -> {count_substrings(s)} палиндромных подстрок')

    print("\n--- Демонстрация Palindrome Partitioning ---")
    print(f'"aab" -> {partition("aab")}')
