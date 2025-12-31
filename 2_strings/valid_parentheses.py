# Valid Parentheses (LeetCode 20)
# https://leetcode.com/problems/valid-parentheses/
#
# ============================================================================
# ОПИСАНИЕ ЗАДАЧИ
# ============================================================================
# Дана строка, содержащая только символы '(', ')', '{', '}', '[', ']'.
# Определить, является ли строка валидной (правильно расставлены скобки).
#
# Валидная строка должна удовлетворять условиям:
# 1. Каждая открывающая скобка закрывается скобкой того же типа
# 2. Скобки закрываются в правильном порядке
# 3. Каждой закрывающей скобке соответствует открывающая того же типа
#
# Примеры:
# "()"       -> True
# "()[]{}"   -> True
# "(]"       -> False
# "([)]"     -> False (неправильный порядок!)
# "{[]}"     -> True (вложенные скобки)
#
# ============================================================================
# Частота на интервью: ★★★ (ОЧЕНЬ ЧАСТО)
# Классическая задача на стек. Встречается в Google, Amazon, Facebook, Microsoft.
# Обязательна к знанию — одна из самых популярных задач на собеседованиях.
# ============================================================================
#
# КЛЮЧЕВАЯ ИДЕЯ: Стек (Stack)
# - Открывающую скобку кладём в стек
# - Закрывающую скобку сравниваем с вершиной стека
# - Если совпадает — извлекаем из стека (pop)
# - Если не совпадает — строка невалидна
# - В конце стек должен быть пуст
#
# Почему стек? LIFO (Last In, First Out) — последняя открытая скобка
# должна быть закрыта первой. Это идеально соответствует принципу стека!
#
# ============================================================================


def is_valid(s: str) -> bool:
    """
    Проверка валидности строки со скобками.

    Время: O(n) — один проход по строке
    Память: O(n) — в худшем случае все символы — открывающие скобки

    Args:
        s: строка, содержащая только скобки

    Returns:
        True если скобки расставлены правильно, иначе False
    """
    # Стек для хранения открывающих скобок
    stack = []

    # Маппинг: закрывающая -> соответствующая открывающая
    # Используем закрывающую как ключ, т.к. именно её мы проверяем
    brackets = {
        ')': '(',
        '}': '{',
        ']': '['
    }

    for char in s:
        if char in brackets:
            # Это закрывающая скобка
            # Проверяем: есть ли что-то в стеке и совпадает ли?
            if not stack or stack[-1] != brackets[char]:
                return False
            stack.pop()  # Убираем соответствующую открывающую
        else:
            # Это открывающая скобка — кладём в стек
            stack.append(char)

    # Валидно, только если стек пуст (все скобки закрыты)
    return len(stack) == 0


def is_valid_verbose(s: str) -> bool:
    """
    Более подробная версия с детальными комментариями.
    Полезна для понимания алгоритма шаг за шагом.
    """
    stack = []

    for i, char in enumerate(s):
        # Открывающие скобки просто добавляем в стек
        if char in '({[':
            stack.append(char)
            # print(f"Позиция {i}: открывающая '{char}', стек: {stack}")

        # Закрывающие скобки — проверяем соответствие
        elif char in ')}]':
            # Если стек пуст — нечего закрывать
            if not stack:
                # print(f"Позиция {i}: закрывающая '{char}', но стек пуст!")
                return False

            # Извлекаем последнюю открывающую
            top = stack.pop()

            # Проверяем соответствие пар
            if char == ')' and top != '(':
                return False
            if char == '}' and top != '{':
                return False
            if char == ']' and top != '[':
                return False

            # print(f"Позиция {i}: закрывающая '{char}' соответствует '{top}', стек: {stack}")

    # Если в стеке остались незакрытые скобки — невалидно
    return len(stack) == 0


# ============================================================================
# СВЯЗАННЫЕ ЗАДАЧИ
# ============================================================================

# ----------------------------------------------------------------------------
# Задача: Minimum Add to Make Parentheses Valid (LeetCode 921)
# https://leetcode.com/problems/minimum-add-to-make-parentheses-valid/
# Частота на интервью: ★★☆ (средне — Facebook, Amazon)
# ----------------------------------------------------------------------------

def min_add_to_make_valid(s: str) -> int:
    """
    Минимальное количество скобок для добавления, чтобы строка стала валидной.

    Строка содержит только '(' и ')'.

    Пример:
    "())" -> 1 (нужно добавить '(' в начало)
    "(((" -> 3 (нужно добавить ')' в конец)
    "()" -> 0 (уже валидна)
    "()))((" -> 4 (нужно 2 '(' и 2 ')')

    ИДЕЯ: Считаем несбалансированные скобки
    - open_count: открывающие без пары
    - close_count: закрывающие без пары

    Время: O(n)
    Память: O(1) — не используем стек, только счётчики!
    """
    open_count = 0   # Непарные открывающие '('
    close_count = 0  # Непарные закрывающие ')'

    for char in s:
        if char == '(':
            open_count += 1  # Пока не закрыта
        elif char == ')':
            if open_count > 0:
                open_count -= 1  # Нашли пару для '('
            else:
                close_count += 1  # Лишняя закрывающая

    # Нужно добавить: close_count '(' + open_count ')'
    return open_count + close_count


# ----------------------------------------------------------------------------
# Задача: Longest Valid Parentheses (LeetCode 32)
# https://leetcode.com/problems/longest-valid-parentheses/
# Частота на интервью: ★★☆ (средне — сложная, но популярная)
# HARD задача!
# ----------------------------------------------------------------------------

def longest_valid_parentheses(s: str) -> int:
    """
    Найти длину самой длинной валидной подстроки со скобками.

    Пример:
    "(()" -> 2 (подстрока "()")
    ")()())" -> 4 (подстрока "()()")
    "" -> 0

    ПОДХОД: Стек с индексами

    КЛЮЧЕВАЯ ИДЕЯ:
    - В стеке храним ИНДЕКСЫ, не сами скобки
    - Инициализируем стек значением -1 (граница до первой валидной подстроки)
    - При '(' кладём индекс в стек
    - При ')' извлекаем из стека:
      - Если стек пуст — кладём текущий индекс как новую границу
      - Иначе — вычисляем длину: текущий индекс - вершина стека

    Время: O(n)
    Память: O(n)
    """
    stack = [-1]  # Граница: индекс перед первой возможной валидной подстрокой
    max_length = 0

    for i, char in enumerate(s):
        if char == '(':
            stack.append(i)  # Запоминаем позицию открывающей
        else:  # char == ')'
            stack.pop()  # Пытаемся сопоставить с открывающей

            if not stack:
                # Стек пуст = нет открывающей для этой ')'
                # Запоминаем эту позицию как новую границу
                stack.append(i)
            else:
                # Вычисляем длину текущей валидной подстроки
                # i - stack[-1] даёт длину от границы до текущей позиции
                current_length = i - stack[-1]
                max_length = max(max_length, current_length)

    return max_length


def longest_valid_parentheses_dp(s: str) -> int:
    """
    Альтернативное решение через динамическое программирование.

    dp[i] = длина самой длинной валидной подстроки, ЗАКАНЧИВАЮЩЕЙСЯ на позиции i

    Переходы:
    1. s[i] == '(' → dp[i] = 0 (валидная строка не может заканчиваться на '(')
    2. s[i] == ')':
       - Если s[i-1] == '(' → dp[i] = dp[i-2] + 2 (паттерн "...()")
       - Если s[i-1] == ')' и s[i - dp[i-1] - 1] == '(' →
         dp[i] = dp[i-1] + 2 + dp[i - dp[i-1] - 2] (паттерн "...))")

    Время: O(n)
    Память: O(n)
    """
    if not s:
        return 0

    n = len(s)
    dp = [0] * n

    for i in range(1, n):
        if s[i] == ')':
            if s[i - 1] == '(':
                # Паттерн: "()" — добавляем 2 к предыдущей валидной подстроке
                dp[i] = (dp[i - 2] if i >= 2 else 0) + 2

            elif dp[i - 1] > 0:
                # Паттерн: "))" — ищем соответствующую '('
                # Позиция потенциальной открывающей скобки
                j = i - dp[i - 1] - 1

                if j >= 0 and s[j] == '(':
                    # Нашли '(' для текущей ')'
                    dp[i] = dp[i - 1] + 2
                    # Добавляем длину валидной подстроки ДО найденной '('
                    if j >= 1:
                        dp[i] += dp[j - 1]

    return max(dp) if dp else 0


# ----------------------------------------------------------------------------
# Задача: Generate Parentheses (LeetCode 22)
# https://leetcode.com/problems/generate-parentheses/
# Частота на интервью: ★★★ (очень часто — Google, Amazon, Facebook)
# ----------------------------------------------------------------------------

def generate_parenthesis(n: int) -> list[str]:
    """
    Сгенерировать все комбинации из n пар правильно расставленных скобок.

    Пример:
    n = 1 -> ["()"]
    n = 2 -> ["(())", "()()"]
    n = 3 -> ["((()))", "(()())", "(())()", "()(())", "()()()"]

    ПОДХОД: Backtracking (перебор с возвратом)

    ПРАВИЛА генерации:
    1. Можно добавить '(' если open < n
    2. Можно добавить ')' если close < open

    Эти правила гарантируют, что мы генерируем ТОЛЬКО валидные комбинации!

    Время: O(4^n / √n) — n-ое число Каталана
    Память: O(n) — глубина рекурсии
    """
    result = []

    def backtrack(current: str, open_count: int, close_count: int):
        """
        current: текущая строка
        open_count: сколько '(' использовано
        close_count: сколько ')' использовано
        """
        # Базовый случай: использовали все скобки
        if len(current) == 2 * n:
            result.append(current)
            return

        # Можем добавить '(' если не использовали все n
        if open_count < n:
            backtrack(current + '(', open_count + 1, close_count)

        # Можем добавить ')' только если open > close
        # (нельзя закрыть то, что не открыто)
        if close_count < open_count:
            backtrack(current + ')', open_count, close_count + 1)

    backtrack('', 0, 0)
    return result


def generate_parenthesis_iterative(n: int) -> list[str]:
    """
    Итеративная версия через очередь (BFS-подход).

    Полезна, если хотите избежать рекурсии.
    """
    from collections import deque

    # (текущая строка, open_count, close_count)
    queue = deque([('', 0, 0)])
    result = []

    while queue:
        current, open_count, close_count = queue.popleft()

        if len(current) == 2 * n:
            result.append(current)
            continue

        if open_count < n:
            queue.append((current + '(', open_count + 1, close_count))

        if close_count < open_count:
            queue.append((current + ')', open_count, close_count + 1))

    return result


# ============================================================================
# ШПАРГАЛКА ПО ЗАДАЧАМ НА СКОБКИ
# ============================================================================
#
# 1. ВАЛИДАЦИЯ (Valid Parentheses):
#    - Используй стек
#    - Открывающую — в стек, закрывающую — сравни с вершиной
#    - В конце стек должен быть пуст
#
# 2. ПОДСЧЁТ МИНИМАЛЬНЫХ ДОБАВЛЕНИЙ:
#    - Два счётчика: open_count и close_count
#    - O(1) по памяти!
#
# 3. МАКСИМАЛЬНАЯ ДЛИНА ВАЛИДНОЙ ПОДСТРОКИ:
#    - Стек с ИНДЕКСАМИ (не символами!)
#    - Инициализация: stack = [-1]
#    - При пустом стеке после pop — кладём текущий индекс
#
# 4. ГЕНЕРАЦИЯ ВСЕХ КОМБИНАЦИЙ:
#    - Backtracking
#    - Правило: можно ')' только если close < open
#
# ============================================================================


# Tests
if __name__ == "__main__":
    # Тесты is_valid
    assert is_valid("()") == True
    assert is_valid("()[]{}") == True
    assert is_valid("(]") == False
    assert is_valid("([)]") == False
    assert is_valid("{[]}") == True
    assert is_valid("") == True
    assert is_valid("(") == False
    assert is_valid("((") == False
    assert is_valid(")(") == False
    print("is_valid: OK")

    # Тесты min_add_to_make_valid
    assert min_add_to_make_valid("())") == 1
    assert min_add_to_make_valid("(((") == 3
    assert min_add_to_make_valid("()") == 0
    assert min_add_to_make_valid("()))((") == 4
    print("min_add_to_make_valid: OK")

    # Тесты longest_valid_parentheses
    assert longest_valid_parentheses("(()") == 2
    assert longest_valid_parentheses(")()())") == 4
    assert longest_valid_parentheses("") == 0
    assert longest_valid_parentheses("()(()") == 2
    assert longest_valid_parentheses("(()())") == 6
    print("longest_valid_parentheses: OK")

    # Тесты longest_valid_parentheses_dp
    assert longest_valid_parentheses_dp("(()") == 2
    assert longest_valid_parentheses_dp(")()())") == 4
    assert longest_valid_parentheses_dp("(()())") == 6
    print("longest_valid_parentheses_dp: OK")

    # Тесты generate_parenthesis
    assert generate_parenthesis(1) == ["()"]
    assert set(generate_parenthesis(2)) == {"(())", "()()"}
    assert len(generate_parenthesis(3)) == 5
    print("generate_parenthesis: OK")

    print("\n" + "=" * 50)
    print("Все тесты пройдены!")
    print("=" * 50)

    # Демонстрация
    print("\n--- Демонстрация Valid Parentheses ---")
    test_cases = ["()", "()[]{}", "(]", "([)]", "{[]}"]
    for s in test_cases:
        print(f'"{s}" -> {is_valid(s)}')

    print("\n--- Демонстрация Generate Parentheses ---")
    for n in range(1, 4):
        print(f"n={n}: {generate_parenthesis(n)}")
