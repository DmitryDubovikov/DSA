# Course Schedule (Topological Sort)
# https://leetcode.com/problems/course-schedule/
# https://leetcode.com/problems/course-schedule-ii/
# Частота на интервью: ★★★ (очень часто — классика на графы и топологическую сортировку)
#
# Задача: есть numCourses курсов (0 до numCourses-1) и список prerequisites,
# где prerequisites[i] = [ai, bi] означает, что для курса ai нужно сначала
# пройти курс bi.
#
# Course Schedule I: можно ли пройти все курсы? (есть ли цикл?)
# Course Schedule II: вернуть порядок прохождения курсов
#
# Пример:
#   numCourses = 4, prerequisites = [[1,0], [2,0], [3,1], [3,2]]
#   Output: [0, 1, 2, 3] или [0, 2, 1, 3] — любой топологический порядок
#
#   Визуализация:
#        0
#       / \
#      1   2
#       \ /
#        3
#
#   Чтобы пройти 3, нужно пройти 1 и 2. Для них нужен 0.
#
# ============================================================================
# КЛЮЧЕВАЯ ИДЕЯ
# ============================================================================
#
# Это классическая задача на ТОПОЛОГИЧЕСКУЮ СОРТИРОВКУ!
#
# Топологическая сортировка — линейный порядок вершин DAG (направленного
# ациклического графа), при котором для каждого ребра (u, v) вершина u
# идёт раньше v.
#
# Существует тогда и только тогда, когда граф НЕ содержит циклов!
#
# Два классических алгоритма:
# 1. DFS с обнаружением циклов (алгоритм Тарьяна)
# 2. BFS с подсчётом входящих рёбер (алгоритм Кана)
#
# ============================================================================

from collections import deque, defaultdict
from typing import List, Optional


# ============================================================================
# COURSE SCHEDULE I — МОЖНО ЛИ ПРОЙТИ ВСЕ КУРСЫ?
# ============================================================================

def can_finish_dfs(numCourses: int, prerequisites: List[List[int]]) -> bool:
    """
    Course Schedule I через DFS — проверка на наличие цикла.

    Используем "три цвета" для вершин:
    - WHITE (0): не посещена
    - GRAY (1): в процессе обработки (в текущем пути DFS)
    - BLACK (2): полностью обработана

    Если встретили GRAY вершину — нашли цикл (back edge)!

    Время: O(V + E) — V = numCourses, E = len(prerequisites)
    Память: O(V + E) — для графа и рекурсии
    """
    # Строим граф: course -> список курсов, которые от него зависят
    graph = defaultdict(list)
    for course, prereq in prerequisites:
        graph[prereq].append(course)

    WHITE, GRAY, BLACK = 0, 1, 2
    color = [WHITE] * numCourses

    def has_cycle(course: int) -> bool:
        """
        Возвращает True, если обнаружен цикл при DFS из course.
        """
        color[course] = GRAY  # Начинаем обработку

        for next_course in graph[course]:
            if color[next_course] == GRAY:
                # Нашли вершину в текущем пути — цикл!
                return True
            if color[next_course] == WHITE:
                if has_cycle(next_course):
                    return True

        color[course] = BLACK  # Завершили обработку
        return False

    # Проверяем все курсы (граф может быть несвязным)
    for course in range(numCourses):
        if color[course] == WHITE:
            if has_cycle(course):
                return False  # Цикл найден — невозможно пройти все курсы

    return True  # Циклов нет — можно пройти все курсы


def can_finish_bfs(numCourses: int, prerequisites: List[List[int]]) -> bool:
    """
    Course Schedule I через BFS (алгоритм Кана).

    Идея: топологическая сортировка возможна, если можем "снять" все вершины.

    Алгоритм:
    1. Считаем in-degree (количество входящих рёбер) для каждой вершины
    2. Добавляем в очередь все вершины с in-degree = 0
    3. Снимаем вершину из очереди, уменьшаем in-degree соседей
    4. Если in-degree соседа стал 0 — добавляем в очередь
    5. Если обработали все вершины — циклов нет

    Время: O(V + E)
    Память: O(V + E)

    Преимущество BFS: не зависит от глубины рекурсии
    """
    # Строим граф и считаем in-degree
    graph = defaultdict(list)
    in_degree = [0] * numCourses

    for course, prereq in prerequisites:
        graph[prereq].append(course)
        in_degree[course] += 1

    # Очередь: курсы, у которых выполнены все prerequisites
    queue = deque()
    for course in range(numCourses):
        if in_degree[course] == 0:
            queue.append(course)

    processed = 0  # Счётчик обработанных курсов

    while queue:
        course = queue.popleft()
        processed += 1

        for next_course in graph[course]:
            in_degree[next_course] -= 1
            if in_degree[next_course] == 0:
                queue.append(next_course)

    # Если обработали все курсы — циклов нет
    return processed == numCourses


# ============================================================================
# COURSE SCHEDULE II — ВЕРНУТЬ ПОРЯДОК КУРСОВ
# ============================================================================

def find_order_dfs(numCourses: int, prerequisites: List[List[int]]) -> List[int]:
    """
    Course Schedule II через DFS — возвращает топологический порядок.

    Ключевая идея: добавляем вершину в результат ПОСЛЕ обработки всех соседей.
    Это даёт обратный топологический порядок → разворачиваем в конце.

    Почему это работает?
    - Когда завершаем DFS для вершины v, все вершины, достижимые из v,
      уже добавлены в результат
    - Значит v должна идти ПЕРЕД ними в топологическом порядке
    - Добавляем в конец списка → получаем обратный порядок

    Время: O(V + E)
    Память: O(V + E)
    """
    graph = defaultdict(list)
    for course, prereq in prerequisites:
        graph[prereq].append(course)

    WHITE, GRAY, BLACK = 0, 1, 2
    color = [WHITE] * numCourses
    result = []

    def dfs(course: int) -> bool:
        """
        Возвращает True, если обнаружен цикл.
        Добавляет курс в result после обработки всех зависимостей.
        """
        color[course] = GRAY

        for next_course in graph[course]:
            if color[next_course] == GRAY:
                return True  # Цикл!
            if color[next_course] == WHITE:
                if dfs(next_course):
                    return True

        color[course] = BLACK
        result.append(course)  # Добавляем ПОСЛЕ обработки соседей
        return False

    for course in range(numCourses):
        if color[course] == WHITE:
            if dfs(course):
                return []  # Цикл — порядок невозможен

    # Результат в обратном порядке
    return result[::-1]


def find_order_bfs(numCourses: int, prerequisites: List[List[int]]) -> List[int]:
    """
    Course Schedule II через BFS (алгоритм Кана) — возвращает топологический порядок.

    Алгоритм Кана естественно даёт топологический порядок:
    вершины добавляются в порядке "снятия" из графа.

    Время: O(V + E)
    Память: O(V + E)

    На интервью этот подход часто предпочтительнее DFS:
    - Проще объяснить
    - Не зависит от рекурсии
    - Порядок не нужно разворачивать
    """
    graph = defaultdict(list)
    in_degree = [0] * numCourses

    for course, prereq in prerequisites:
        graph[prereq].append(course)
        in_degree[course] += 1

    # Начинаем с курсов без prerequisites
    queue = deque()
    for course in range(numCourses):
        if in_degree[course] == 0:
            queue.append(course)

    result = []

    while queue:
        course = queue.popleft()
        result.append(course)

        for next_course in graph[course]:
            in_degree[next_course] -= 1
            if in_degree[next_course] == 0:
                queue.append(next_course)

    # Если не все курсы обработаны — есть цикл
    if len(result) != numCourses:
        return []

    return result


# ============================================================================
# СРАВНЕНИЕ DFS И BFS ПОДХОДОВ
# ============================================================================
#
# Характеристика      | DFS (Тарьян)          | BFS (Кан)
# --------------------|------------------------|------------------------
# Сложность           | O(V + E)              | O(V + E)
# Память              | O(V + E) + стек       | O(V + E)
# Обнаружение цикла   | Через "три цвета"     | processed < numCourses
# Порядок результата  | Обратный (reverse)    | Прямой
# Рекурсия            | Да (или явный стек)   | Нет
# Интуитивность       | Сложнее               | Проще
#
# ============================================================================


# ============================================================================
# ВАРИАЦИИ ЗАДАЧИ (часто спрашивают как follow-up)
# ============================================================================

def minimum_semesters(n: int, relations: List[List[int]]) -> int:
    """
    Parallel Courses (LeetCode 1136)
    Частота на интервью: ★★☆

    Найти минимальное количество семестров для прохождения всех курсов,
    если за один семестр можно проходить любое количество курсов
    без взаимных зависимостей.

    Это длина самого длинного пути в DAG + 1 (критический путь).

    Используем BFS с подсчётом "уровней".

    Время: O(V + E)
    Память: O(V + E)
    """
    graph = defaultdict(list)
    in_degree = [0] * (n + 1)  # Курсы нумеруются с 1

    for prereq, course in relations:
        graph[prereq].append(course)
        in_degree[course] += 1

    # Курсы без prerequisites — первый семестр
    queue = deque()
    for course in range(1, n + 1):
        if in_degree[course] == 0:
            queue.append(course)

    semesters = 0
    processed = 0

    while queue:
        semesters += 1
        # Обрабатываем все курсы текущего уровня
        level_size = len(queue)

        for _ in range(level_size):
            course = queue.popleft()
            processed += 1

            for next_course in graph[course]:
                in_degree[next_course] -= 1
                if in_degree[next_course] == 0:
                    queue.append(next_course)

    # Если не все курсы обработаны — есть цикл
    return semesters if processed == n else -1


def all_ancestors(n: int, edges: List[List[int]]) -> List[List[int]]:
    """
    All Ancestors of a Node in a Directed Acyclic Graph (LeetCode 2192)
    Частота на интервью: ★☆☆

    Для каждой вершины найти всех её "предков" (вершины, из которых
    можно достичь данной).

    Используем BFS в топологическом порядке и накапливаем предков.

    Время: O(V × (V + E))
    Память: O(V²)
    """
    graph = defaultdict(list)
    in_degree = [0] * n

    for u, v in edges:
        graph[u].append(v)
        in_degree[v] += 1

    # ancestors[i] = множество предков вершины i
    ancestors = [set() for _ in range(n)]

    queue = deque()
    for node in range(n):
        if in_degree[node] == 0:
            queue.append(node)

    while queue:
        node = queue.popleft()

        for neighbor in graph[node]:
            # neighbor наследует всех предков node + самого node
            ancestors[neighbor].add(node)
            ancestors[neighbor].update(ancestors[node])

            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    # Преобразуем множества в отсортированные списки
    return [sorted(a) for a in ancestors]


def alien_dictionary(words: List[str]) -> str:
    """
    Alien Dictionary (LeetCode 269)
    Частота на интервью: ★★★

    Дан список слов, отсортированных в "инопланетном" алфавите.
    Вернуть порядок букв в этом алфавите.

    Это топологическая сортировка!
    - Сравниваем соседние слова
    - Первая различающаяся буква даёт ребро в графе

    Время: O(C) где C — суммарная длина всех слов
    Память: O(1) — алфавит фиксированного размера (26 букв)
    """
    # Строим граф из сравнений соседних слов
    graph = defaultdict(set)
    in_degree = {c: 0 for word in words for c in word}

    for i in range(len(words) - 1):
        w1, w2 = words[i], words[i + 1]

        # Особый случай: ["abc", "ab"] — некорректный порядок!
        if len(w1) > len(w2) and w1[:len(w2)] == w2:
            return ""

        # Находим первую различающуюся букву
        for c1, c2 in zip(w1, w2):
            if c1 != c2:
                if c2 not in graph[c1]:
                    graph[c1].add(c2)
                    in_degree[c2] += 1
                break  # Только первое различие информативно!

    # BFS топологическая сортировка
    queue = deque()
    for c in in_degree:
        if in_degree[c] == 0:
            queue.append(c)

    result = []
    while queue:
        c = queue.popleft()
        result.append(c)

        for neighbor in graph[c]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    # Если не все буквы в результате — есть цикл
    if len(result) != len(in_degree):
        return ""

    return "".join(result)


def find_all_recipes(
    recipes: List[str],
    ingredients: List[List[str]],
    supplies: List[str]
) -> List[str]:
    """
    Find All Possible Recipes from Given Supplies (LeetCode 2115)
    Частота на интервью: ★★☆

    Даны рецепты с ингредиентами и начальные запасы.
    Найти все рецепты, которые можно приготовить.

    Это вариация топологической сортировки с "доступными" вершинами.

    Время: O(R × I) где R — рецепты, I — ингредиенты
    Память: O(R × I)
    """
    # Граф: ингредиент -> какие рецепты его требуют
    recipe_set = set(recipes)
    available = set(supplies)

    # Для каждого рецепта считаем, сколько ингредиентов ещё нужно
    needed = {}
    graph = defaultdict(list)

    for i, recipe in enumerate(recipes):
        count = 0
        for ing in ingredients[i]:
            if ing not in available:
                count += 1
                graph[ing].append(recipe)
        needed[recipe] = count

    # Начинаем с рецептов, где все ингредиенты доступны
    queue = deque()
    for recipe in recipes:
        if needed[recipe] == 0:
            queue.append(recipe)

    result = []

    while queue:
        recipe = queue.popleft()
        result.append(recipe)
        available.add(recipe)  # Рецепт можно приготовить!

        # Обновляем зависимые рецепты
        for dependent in graph[recipe]:
            needed[dependent] -= 1
            if needed[dependent] == 0:
                queue.append(dependent)

    return result


# ============================================================================
# ТЕСТЫ
# ============================================================================

if __name__ == "__main__":
    # Тест 1: Course Schedule I — можно пройти
    assert can_finish_dfs(4, [[1, 0], [2, 0], [3, 1], [3, 2]]) == True
    assert can_finish_bfs(4, [[1, 0], [2, 0], [3, 1], [3, 2]]) == True

    # Тест 2: Course Schedule I — нельзя пройти (цикл)
    assert can_finish_dfs(2, [[1, 0], [0, 1]]) == False
    assert can_finish_bfs(2, [[1, 0], [0, 1]]) == False

    # Тест 3: Course Schedule I — пустые prerequisites
    assert can_finish_dfs(3, []) == True
    assert can_finish_bfs(3, []) == True

    # Тест 4: Course Schedule II — получить порядок
    order_dfs = find_order_dfs(4, [[1, 0], [2, 0], [3, 1], [3, 2]])
    order_bfs = find_order_bfs(4, [[1, 0], [2, 0], [3, 1], [3, 2]])

    # Проверяем, что порядок корректный
    def is_valid_order(order, prerequisites):
        pos = {course: i for i, course in enumerate(order)}
        for course, prereq in prerequisites:
            if pos[prereq] >= pos[course]:
                return False
        return True

    assert len(order_dfs) == 4 and is_valid_order(order_dfs, [[1, 0], [2, 0], [3, 1], [3, 2]])
    assert len(order_bfs) == 4 and is_valid_order(order_bfs, [[1, 0], [2, 0], [3, 1], [3, 2]])

    # Тест 5: Course Schedule II — цикл
    assert find_order_dfs(2, [[1, 0], [0, 1]]) == []
    assert find_order_bfs(2, [[1, 0], [0, 1]]) == []

    # Тест 6: Minimum Semesters
    assert minimum_semesters(3, [[1, 3], [2, 3]]) == 2
    assert minimum_semesters(3, [[1, 2], [2, 3], [3, 1]]) == -1  # Цикл

    # Тест 7: Alien Dictionary
    assert alien_dictionary(["wrt", "wrf", "er", "ett", "rftt"]) == "wertf"
    assert alien_dictionary(["z", "x"]) == "zx"
    assert alien_dictionary(["z", "x", "z"]) == ""  # Противоречие

    print("Все тесты пройдены!")

    # Демонстрация
    print("\n" + "=" * 60)
    print("ДЕМОНСТРАЦИЯ")
    print("=" * 60)

    print("\n--- Course Schedule ---")
    numCourses = 4
    prerequisites = [[1, 0], [2, 0], [3, 1], [3, 2]]
    print(f"Курсов: {numCourses}")
    print(f"Prerequisites: {prerequisites}")
    print(f"Можно пройти все: {can_finish_bfs(numCourses, prerequisites)}")
    print(f"Порядок (BFS): {find_order_bfs(numCourses, prerequisites)}")
    print(f"Порядок (DFS): {find_order_dfs(numCourses, prerequisites)}")

    print("\n--- Граф зависимостей ---")
    print("     0")
    print("    / \\")
    print("   1   2")
    print("    \\ /")
    print("     3")
    print("\nЧтобы пройти курс 3, нужно сначала пройти 1 и 2.")
    print("Для 1 и 2 нужен курс 0.")

    print("\n--- Alien Dictionary ---")
    words = ["wrt", "wrf", "er", "ett", "rftt"]
    print(f"Слова: {words}")
    print(f"Порядок букв: {alien_dictionary(words)}")
