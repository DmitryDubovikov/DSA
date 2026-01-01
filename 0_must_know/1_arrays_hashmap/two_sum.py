# Two Sum
# https://leetcode.com/problems/two-sum/
# Частота на интервью: ★★★ (очень часто — классика, must know)
#
# Задача: Дан массив целых чисел nums и целевое значение target.
# Вернуть индексы двух чисел, сумма которых равна target.
# Гарантируется, что существует ровно одно решение.
#
# Пример:
#   Input: nums = [2, 7, 11, 15], target = 9
#   Output: [0, 1]  (потому что nums[0] + nums[1] = 2 + 7 = 9)
#
# ============================================================================
# КЛЮЧЕВАЯ ИДЕЯ:
# ============================================================================
# Вместо перебора всех пар O(n²), используем HashMap для поиска дополнения.
# Для каждого числа x нам нужно найти число (target - x).
# HashMap позволяет проверить наличие числа за O(1).
#
# ПОЧЕМУ ЭТО РАБОТАЕТ:
# - Если a + b = target, то b = target - a
# - Когда мы встречаем число a, проверяем: есть ли (target - a) в HashMap?
# - Если да — нашли пару. Если нет — добавляем a в HashMap для будущих проверок.
#
# СЛОЖНОСТЬ:
# - Время: O(n) — один проход по массиву, каждая операция с HashMap за O(1)
# - Память: O(n) — храним до n элементов в HashMap


def two_sum(nums: list[int], target: int) -> list[int]:
    """
    Находит индексы двух чисел, сумма которых равна target.

    Алгоритм: One-pass HashMap
    - Проходим по массиву один раз
    - Для каждого числа вычисляем "дополнение" (complement = target - num)
    - Если дополнение уже есть в HashMap — возвращаем индексы
    - Иначе добавляем текущее число в HashMap
    """
    # HashMap: число -> его индекс
    # Ключ — само число, значение — индекс в массиве
    seen = {}

    for i, num in enumerate(nums):
        # Какое число нам нужно, чтобы в сумме получить target?
        complement = target - num

        # Проверяем: встречали ли мы такое число раньше?
        if complement in seen:
            # Да! Возвращаем индекс дополнения и текущий индекс
            return [seen[complement], i]

        # Нет — запоминаем текущее число и его индекс
        # Важно: добавляем ПОСЛЕ проверки, чтобы не использовать
        # один и тот же элемент дважды
        seen[num] = i

    # По условию задачи решение всегда существует,
    # но для полноты возвращаем пустой список
    return []


# ============================================================================
# АЛЬТЕРНАТИВНЫЕ ПОДХОДЫ (для понимания, почему HashMap лучше):
# ============================================================================

def two_sum_brute_force(nums: list[int], target: int) -> list[int]:
    """
    Наивный подход: перебор всех пар.

    Время: O(n²) — два вложенных цикла
    Память: O(1) — дополнительная память не нужна

    Когда использовать:
    - Очень маленькие массивы (n < 100)
    - Когда память критична
    - На интервью — только чтобы показать, что знаете базовый подход
    """
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):  # j > i, чтобы не считать пару дважды
            if nums[i] + nums[j] == target:
                return [i, j]
    return []


def two_sum_sorted(nums: list[int], target: int) -> list[int]:
    """
    Подход для ОТСОРТИРОВАННОГО массива: два указателя.

    ВАЖНО: Этот метод возвращает индексы в отсортированном массиве!
    Для оригинальной задачи Two Sum он НЕ подходит напрямую,
    но полезен для задачи "Two Sum II - Input Array Is Sorted".

    Время: O(n log n) если нужна сортировка, O(n) если уже отсортирован
    Память: O(1) — только два указателя

    Идея:
    - Левый указатель в начале, правый в конце
    - Если сумма < target: двигаем левый вправо (увеличиваем сумму)
    - Если сумма > target: двигаем правый влево (уменьшаем сумму)
    - Если сумма = target: нашли!
    """
    # Сохраняем оригинальные индексы
    indexed_nums = [(num, i) for i, num in enumerate(nums)]
    indexed_nums.sort(key=lambda x: x[0])

    left, right = 0, len(nums) - 1

    while left < right:
        current_sum = indexed_nums[left][0] + indexed_nums[right][0]

        if current_sum == target:
            # Возвращаем оригинальные индексы
            return sorted([indexed_nums[left][1], indexed_nums[right][1]])
        elif current_sum < target:
            left += 1  # Нужна большая сумма
        else:
            right -= 1  # Нужна меньшая сумма

    return []


# ============================================================================
# ВАРИАЦИИ ЗАДАЧИ (часто спрашивают на интервью):
# ============================================================================

def two_sum_all_pairs(nums: list[int], target: int) -> list[list[int]]:
    """
    Вариация: найти ВСЕ пары индексов с суммой target.

    Пример: nums = [1, 2, 3, 2, 1], target = 3
    Output: [[0, 2], [1, 4], [3, 4]] (пары с суммой 3)
    """
    from collections import defaultdict

    # Храним все индексы для каждого числа
    num_to_indices = defaultdict(list)
    result = []

    for i, num in enumerate(nums):
        complement = target - num

        # Добавляем пары со всеми ранее встреченными дополнениями
        for j in num_to_indices[complement]:
            result.append([j, i])

        num_to_indices[num].append(i)

    return result


def two_sum_count(nums: list[int], target: int) -> int:
    """
    Вариация: посчитать КОЛИЧЕСТВО пар с суммой target.

    Время: O(n)
    Память: O(n)
    """
    from collections import Counter

    count = Counter(nums)
    result = 0

    for num in count:
        complement = target - num

        if complement == num:
            # Особый случай: пара из одинаковых чисел
            # Число сочетаний C(n, 2) = n * (n-1) / 2
            result += count[num] * (count[num] - 1) // 2
        elif complement in count and complement > num:
            # complement > num чтобы не считать пару дважды
            result += count[num] * count[complement]

    return result


# Tests
if __name__ == "__main__":
    # Базовые тесты
    assert two_sum([2, 7, 11, 15], 9) == [0, 1], "Test 1 failed"
    assert two_sum([3, 2, 4], 6) == [1, 2], "Test 2 failed"
    assert two_sum([3, 3], 6) == [0, 1], "Test 3 failed"

    # Тест с отрицательными числами
    assert two_sum([-1, -2, -3, -4, -5], -8) == [2, 4], "Test 4 failed"

    # Тест brute force
    assert two_sum_brute_force([2, 7, 11, 15], 9) == [0, 1], "Brute force test failed"

    # Тест two pointers
    assert sorted(two_sum_sorted([2, 7, 11, 15], 9)) == [0, 1], "Sorted test failed"

    # Тест всех пар
    # [1, 2, 3, 2, 1], target = 3
    # Пары: (0,2)=1+3, (1,4)=2+1, (3,4)=2+1 - но (1,4) это 2+1=3, (3,4) это 2+1=3
    # Индекс 0: 1, complement=2, нет в seen
    # Индекс 1: 2, complement=1, есть [0] -> пара [0,1]
    # Индекс 2: 3, complement=0, нет
    # Индекс 3: 2, complement=1, есть [0] -> пара [0,3]
    # Индекс 4: 1, complement=2, есть [1,3] -> пары [1,4], [3,4]
    pairs = two_sum_all_pairs([1, 2, 3, 2, 1], 3)
    assert len(pairs) == 4, f"All pairs test failed, got {len(pairs)} pairs: {pairs}"

    # Тест подсчёта пар
    assert two_sum_count([1, 1, 1], 2) == 3, "Count test failed"  # 3 пары (0,1), (0,2), (1,2)

    print("Все тесты пройдены!")

    # Демонстрация работы
    print("\n--- Демонстрация ---")
    nums = [2, 7, 11, 15]
    target = 9
    result = two_sum(nums, target)
    print(f"nums = {nums}, target = {target}")
    print(f"Индексы: {result}")
    print(f"Проверка: {nums[result[0]]} + {nums[result[1]]} = {nums[result[0]] + nums[result[1]]}")
