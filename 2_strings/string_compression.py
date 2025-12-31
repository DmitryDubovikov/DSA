# String Compression (LeetCode 443)
# https://leetcode.com/problems/string-compression/
#
# ============================================================================
# ОПИСАНИЕ ЗАДАЧИ
# ============================================================================
# Дан массив символов chars. Сжать его по следующему алгоритму:
# - Группы последовательных одинаковых символов заменяются на символ + количество
# - Если группа состоит из одного символа, количество не пишется
# - Сжатие должно быть выполнено IN-PLACE (на месте)
# - Вернуть новую длину массива
#
# Примеры:
# ["a","a","b","b","c","c","c"] -> ["a","2","b","2","c","3"] -> return 6
# ["a"]                         -> ["a"]                     -> return 1
# ["a","b","b","b","b","b","b","b","b","b","b","b","b"] -> ["a","b","1","2"] -> return 4
#
# ВАЖНО: Число может занимать несколько символов! 12 -> "1", "2"
#
# ============================================================================
# Частота на интервью: ★★☆ (средне)
# Встречается в Facebook, Microsoft, Apple. Хорошая задача на работу с указателями
# и in-place модификацию массива.
# ============================================================================
#
# КЛЮЧЕВАЯ ИДЕЯ: Два указателя
# - read: текущая позиция чтения
# - write: текущая позиция записи
#
# Алгоритм:
# 1. Считаем длину группы одинаковых символов
# 2. Записываем символ
# 3. Если длина > 1, записываем цифры длины
# 4. Переходим к следующей группе
#
# ============================================================================


def compress(chars: list[str]) -> int:
    """
    Сжатие массива символов in-place.

    Время: O(n) — один проход по массиву
    Память: O(1) — только указатели, без дополнительных структур

    Args:
        chars: массив символов для сжатия

    Returns:
        Новая длина сжатого массива
    """
    if not chars:
        return 0

    write = 0  # Позиция для записи результата
    read = 0   # Позиция для чтения

    while read < len(chars):
        char = chars[read]
        count = 0

        # Считаем количество подряд идущих одинаковых символов
        while read < len(chars) and chars[read] == char:
            read += 1
            count += 1

        # Записываем символ
        chars[write] = char
        write += 1

        # Записываем количество, только если > 1
        if count > 1:
            # Преобразуем число в строку и записываем посимвольно
            # Например: 12 -> "12" -> ['1', '2']
            for digit in str(count):
                chars[write] = digit
                write += 1

    return write


def compress_verbose(chars: list[str]) -> int:
    """
    Подробная версия с пошаговыми комментариями.
    """
    if not chars:
        return 0

    n = len(chars)
    write = 0  # Куда записываем результат
    read = 0   # Откуда читаем

    while read < n:
        # Запоминаем текущий символ
        current_char = chars[read]

        # Считаем, сколько раз он повторяется подряд
        group_start = read
        while read < n and chars[read] == current_char:
            read += 1
        group_length = read - group_start

        # print(f"Группа '{current_char}' длиной {group_length}")

        # Записываем символ
        chars[write] = current_char
        write += 1

        # Если длина > 1, записываем цифры
        if group_length > 1:
            # Важно: число может быть многозначным (10 -> "10" -> ['1', '0'])
            length_str = str(group_length)
            for digit in length_str:
                chars[write] = digit
                write += 1

        # print(f"После записи: {chars[:write]}, write={write}, read={read}")

    return write


# ============================================================================
# СВЯЗАННЫЕ ЗАДАЧИ
# ============================================================================

# ----------------------------------------------------------------------------
# Задача: Run Length Encoding (классическая)
# Частота на интервью: ★★☆ (средне — часто как разминочная задача)
# ----------------------------------------------------------------------------

def run_length_encode(s: str) -> str:
    """
    Кодирование длин серий (Run Length Encoding).

    В отличие от LeetCode версии, здесь мы возвращаем новую строку,
    а не модифицируем массив in-place.

    Пример:
    "aaabbc" -> "a3b2c1"
    "wwwwaaadexxxxxx" -> "w4a3d1e1x6"

    Время: O(n)
    Память: O(n) — создаём новую строку
    """
    if not s:
        return ""

    result = []
    count = 1

    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            count += 1
        else:
            result.append(s[i - 1] + str(count))
            count = 1

    # Не забываем последнюю группу!
    result.append(s[-1] + str(count))

    return ''.join(result)


def run_length_decode(s: str) -> str:
    """
    Декодирование RLE строки.

    Пример:
    "a3b2c1" -> "aaabbc"

    Время: O(n)
    Память: O(n)
    """
    result = []
    i = 0

    while i < len(s):
        char = s[i]
        i += 1

        # Собираем все цифры числа
        num_str = ""
        while i < len(s) and s[i].isdigit():
            num_str += s[i]
            i += 1

        count = int(num_str) if num_str else 1
        result.append(char * count)

    return ''.join(result)


# ----------------------------------------------------------------------------
# Задача: Count and Say (LeetCode 38)
# https://leetcode.com/problems/count-and-say/
# Частота на интервью: ★★☆ (средне — Facebook, Google)
# ----------------------------------------------------------------------------

def count_and_say(n: int) -> str:
    """
    Сгенерировать n-ую строку последовательности "Count and Say".

    Последовательность:
    1: "1"
    2: "11"     (один 1)
    3: "21"     (два 1)
    4: "1211"   (один 2, один 1)
    5: "111221" (один 1, один 2, два 1)
    ...

    ИДЕЯ: Итеративно применяем RLE к предыдущей строке.

    Время: O(n * m), где m — длина строки (экспоненциально растёт)
    Память: O(m)
    """
    if n == 1:
        return "1"

    # Начинаем с "1"
    result = "1"

    for _ in range(n - 1):
        # Применяем "описание" к текущей строке
        result = describe(result)

    return result


def describe(s: str) -> str:
    """
    Вспомогательная функция: описывает строку методом Count and Say.

    "111221" -> "три 1, два 2, один 1" -> "312211"
    """
    result = []
    i = 0

    while i < len(s):
        char = s[i]
        count = 0

        # Считаем одинаковые символы
        while i < len(s) and s[i] == char:
            i += 1
            count += 1

        # Добавляем: количество + символ
        result.append(str(count) + char)

    return ''.join(result)


# ----------------------------------------------------------------------------
# Задача: Decompress Run-Length Encoded List (LeetCode 1313)
# https://leetcode.com/problems/decompress-run-length-encoded-list/
# Частота на интервью: ★☆☆ (редко — простая задача)
# ----------------------------------------------------------------------------

def decompress_rle_list(nums: list[int]) -> list[int]:
    """
    Декомпрессия списка, закодированного RLE.

    Формат: [freq1, val1, freq2, val2, ...]

    Пример:
    [1, 2, 3, 4] -> [2, 4, 4, 4]
    (1 раз число 2, 3 раза число 4)

    Время: O(сумма всех freq)
    Память: O(сумма всех freq)
    """
    result = []

    for i in range(0, len(nums), 2):
        freq = nums[i]
        val = nums[i + 1]
        result.extend([val] * freq)

    return result


# ----------------------------------------------------------------------------
# Задача: String Compression II (LeetCode 1531) — HARD!
# https://leetcode.com/problems/string-compression-ii/
# Частота на интервью: ★☆☆ (редко — очень сложная)
# ----------------------------------------------------------------------------

def get_length_of_optimal_compression(s: str, k: int) -> int:
    """
    Минимальная длина RLE строки после удаления не более k символов.

    Пример:
    s = "aaabcccd", k = 2
    Удаляем "b" и один "c" -> "aaaccd" -> "a3c2d" -> длина 5

    ПОДХОД: Динамическое программирование

    Состояние: dp[i][j] = минимальная длина RLE для s[i:] с j оставшимися удалениями

    Это HARD задача с DP. Приводим для полноты, но на интервью редко спрашивают.

    Время: O(n² * k)
    Память: O(n * k)
    """
    from functools import lru_cache

    n = len(s)

    @lru_cache(maxsize=None)
    def dp(i: int, k: int) -> int:
        """
        Минимальная длина RLE для s[i:] с k оставшимися удалениями.
        """
        # Базовый случай: осталось k или больше символов — удаляем все
        if k < 0:
            return float('inf')
        if i >= n or n - i <= k:
            return 0

        # Вариант 1: Удалить текущий символ
        result = dp(i + 1, k - 1)

        # Вариант 2: Оставить текущий символ и посчитать группу
        same_count = 0  # Сколько таких же символов
        diff_count = 0  # Сколько других символов (кандидаты на удаление)

        for j in range(i, n):
            if s[j] == s[i]:
                same_count += 1
                # Вычисляем длину представления: a, a2, a10, a100...
                if same_count == 1:
                    encoded_len = 1
                elif same_count <= 9:
                    encoded_len = 2
                elif same_count <= 99:
                    encoded_len = 3
                else:
                    encoded_len = 4

                # Если можем удалить все "лишние" символы
                if diff_count <= k:
                    result = min(result, encoded_len + dp(j + 1, k - diff_count))
            else:
                diff_count += 1

        return result

    return dp(0, k)


# ============================================================================
# ШПАРГАЛКА ПО СЖАТИЮ СТРОК
# ============================================================================
#
# 1. IN-PLACE СЖАТИЕ (LeetCode 443):
#    - Два указателя: read и write
#    - Считаем группу, пишем символ + цифры длины
#    - Внимание: многозначные числа!
#
# 2. RLE (Run Length Encoding):
#    - Кодирование: символ + количество
#    - Декодирование: парсим число после символа
#
# 3. COUNT AND SAY:
#    - Итеративно "описываем" строку
#    - "111" -> "31" (три единицы)
#
# 4. ОПТИМАЛЬНОЕ СЖАТИЕ (HARD):
#    - DP с мемоизацией
#    - Состояние: (позиция, оставшиеся удаления)
#
# ============================================================================


# Tests
if __name__ == "__main__":
    # Тесты compress
    chars1 = ["a", "a", "b", "b", "c", "c", "c"]
    assert compress(chars1) == 6
    assert chars1[:6] == ["a", "2", "b", "2", "c", "3"]

    chars2 = ["a"]
    assert compress(chars2) == 1
    assert chars2[:1] == ["a"]

    chars3 = ["a", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b", "b"]
    assert compress(chars3) == 4
    assert chars3[:4] == ["a", "b", "1", "2"]

    chars4 = ["a", "a", "a", "a", "a", "a", "a", "a", "a", "a"]  # 10 'a'
    assert compress(chars4) == 3
    assert chars4[:3] == ["a", "1", "0"]

    print("compress: OK")

    # Тесты run_length_encode
    assert run_length_encode("aaabbc") == "a3b2c1"
    assert run_length_encode("a") == "a1"
    assert run_length_encode("") == ""
    print("run_length_encode: OK")

    # Тесты run_length_decode
    assert run_length_decode("a3b2c1") == "aaabbc"
    assert run_length_decode("a1") == "a"
    print("run_length_decode: OK")

    # Тесты count_and_say
    assert count_and_say(1) == "1"
    assert count_and_say(2) == "11"
    assert count_and_say(3) == "21"
    assert count_and_say(4) == "1211"
    assert count_and_say(5) == "111221"
    print("count_and_say: OK")

    # Тесты decompress_rle_list
    assert decompress_rle_list([1, 2, 3, 4]) == [2, 4, 4, 4]
    assert decompress_rle_list([1, 1, 2, 3]) == [1, 3, 3]
    print("decompress_rle_list: OK")

    print("\n" + "=" * 50)
    print("Все тесты пройдены!")
    print("=" * 50)

    # Демонстрация
    print("\n--- Демонстрация String Compression ---")
    demo_chars = ["a", "a", "b", "b", "c", "c", "c"]
    print(f"До: {demo_chars}")
    length = compress(demo_chars)
    print(f"После: {demo_chars[:length]} (длина {length})")

    print("\n--- Демонстрация Count and Say ---")
    for i in range(1, 7):
        print(f"n={i}: {count_and_say(i)}")
