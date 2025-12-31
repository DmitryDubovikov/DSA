# Graph BFS / DFS Traversal
# Частота на интервью: ★★★ (очень часто — фундамент для всех задач на графы)
#
# Обход графа — это базовая операция, на которой строятся почти все алгоритмы
# на графах: поиск пути, обнаружение циклов, топологическая сортировка и т.д.
#
# ============================================================================
# ПРЕДСТАВЛЕНИЕ ГРАФА
# ============================================================================
#
# 1. Список смежности (Adjacency List) — самый популярный на интервью:
#    graph = {0: [1, 2], 1: [2], 2: [0, 3], 3: [3]}
#    или
#    graph = [[1, 2], [2], [0, 3], [3]]  # индекс = номер вершины
#
# 2. Матрица смежности (Adjacency Matrix):
#    matrix[i][j] = 1 если есть ребро от i к j
#    Занимает O(V²) памяти, но проверка ребра за O(1)
#
# 3. Список рёбер (Edge List):
#    edges = [(0, 1), (0, 2), (1, 2), (2, 3)]
#    Компактно, но поиск соседей за O(E)
#
# На интервью обычно дают список смежности или просят построить его из рёбер.
#
# ============================================================================
# BFS vs DFS — КОГДА ЧТО ИСПОЛЬЗОВАТЬ
# ============================================================================
#
# BFS (Breadth-First Search):
# - Находит КРАТЧАЙШИЙ путь в невзвешенном графе
# - Обходит по "уровням" (волновой алгоритм)
# - Использует очередь (FIFO)
# - Память: O(V) — хранит весь текущий "фронт"
#
# DFS (Depth-First Search):
# - Идёт "вглубь" до упора, потом возвращается
# - Использует стек (явный или рекурсия)
# - Полезен для: поиска циклов, топологической сортировки, компонент связности
# - Память: O(h) где h — максимальная глубина (для рекурсии)
#
# ============================================================================

from collections import deque
from typing import Optional


def bfs(graph: dict[int, list[int]], start: int) -> list[int]:
    """
    Обход графа в ширину (BFS).

    Алгоритм:
    1. Начинаем с стартовой вершины, добавляем в очередь
    2. Пока очередь не пуста:
       - Извлекаем вершину из начала очереди
       - Для каждого непосещённого соседа: помечаем и добавляем в конец очереди
    3. Порядок обхода соответствует расстоянию от старта

    Время: O(V + E) — посещаем каждую вершину и ребро один раз
    Память: O(V) — для очереди и множества visited

    Args:
        graph: словарь {вершина: [список соседей]}
        start: начальная вершина

    Returns:
        Список вершин в порядке обхода BFS
    """
    if start not in graph:
        return []

    visited = set()       # Множество посещённых вершин
    queue = deque([start])  # Очередь для BFS
    result = []           # Порядок обхода

    visited.add(start)    # Помечаем старт ДО добавления в очередь!

    while queue:
        # Извлекаем из НАЧАЛА очереди (FIFO)
        vertex = queue.popleft()
        result.append(vertex)

        # Обходим всех соседей
        for neighbor in graph.get(vertex, []):
            if neighbor not in visited:
                visited.add(neighbor)  # Помечаем СРАЗУ при обнаружении
                queue.append(neighbor)

    return result


def bfs_shortest_path(
    graph: dict[int, list[int]],
    start: int,
    end: int
) -> Optional[list[int]]:
    """
    Поиск кратчайшего пути в невзвешенном графе через BFS.

    Ключевая идея: BFS обходит граф по уровням (волнам).
    Первый раз, когда мы достигаем вершину — это кратчайший путь!

    Для восстановления пути храним "родителя" для каждой вершины.

    Время: O(V + E)
    Память: O(V)

    Returns:
        Список вершин от start до end, или None если пути нет
    """
    if start not in graph:
        return None

    if start == end:
        return [start]

    visited = {start}
    queue = deque([start])
    parent = {start: None}  # parent[v] = откуда мы пришли в v

    while queue:
        vertex = queue.popleft()

        for neighbor in graph.get(vertex, []):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = vertex
                queue.append(neighbor)

                # Нашли конечную вершину — восстанавливаем путь
                if neighbor == end:
                    path = []
                    current = end
                    while current is not None:
                        path.append(current)
                        current = parent[current]
                    return path[::-1]  # Разворачиваем: от start к end

    return None  # Путь не найден


def dfs_recursive(graph: dict[int, list[int]], start: int) -> list[int]:
    """
    Обход графа в глубину (DFS) — рекурсивная версия.

    Алгоритм:
    1. Помечаем текущую вершину как посещённую
    2. Рекурсивно обходим всех непосещённых соседей
    3. Идём "вглубь" до тупика, затем возвращаемся (backtracking)

    Время: O(V + E)
    Память: O(V) для visited + O(h) для стека рекурсии, где h — макс. глубина

    ВАЖНО: Рекурсивный DFS может вызвать Stack Overflow на глубоких графах!
    В Python лимит рекурсии ~1000 по умолчанию.
    """
    visited = set()
    result = []

    def dfs(vertex: int) -> None:
        visited.add(vertex)
        result.append(vertex)

        for neighbor in graph.get(vertex, []):
            if neighbor not in visited:
                dfs(neighbor)

    if start in graph:
        dfs(start)

    return result


def dfs_iterative(graph: dict[int, list[int]], start: int) -> list[int]:
    """
    Обход графа в глубину (DFS) — итеративная версия со стеком.

    Преимущества над рекурсией:
    - Не ограничен глубиной рекурсии
    - Можно контролировать порядок обхода
    - Легче добавить дополнительную логику

    Время: O(V + E)
    Память: O(V)

    ВАЖНО: Порядок обхода может отличаться от рекурсивного!
    Если нужен точно такой же порядок — добавляйте соседей в обратном порядке.
    """
    if start not in graph:
        return []

    visited = set()
    stack = [start]  # Явный стек вместо рекурсии
    result = []

    while stack:
        # Извлекаем с КОНЦА стека (LIFO)
        vertex = stack.pop()

        if vertex in visited:
            continue

        visited.add(vertex)
        result.append(vertex)

        # Добавляем соседей в стек
        # Для того же порядка, что и рекурсия — добавляем в обратном порядке
        for neighbor in reversed(graph.get(vertex, [])):
            if neighbor not in visited:
                stack.append(neighbor)

    return result


def has_cycle_undirected(graph: dict[int, list[int]]) -> bool:
    """
    Проверка наличия цикла в НЕОРИЕНТИРОВАННОМ графе через DFS.
    Частота на интервью: ★★☆

    Идея: если мы пришли в вершину, которая уже посещена,
    И это НЕ наш непосредственный родитель — значит есть цикл.

    Время: O(V + E)
    Память: O(V)
    """
    visited = set()

    def dfs(vertex: int, parent: int) -> bool:
        visited.add(vertex)

        for neighbor in graph.get(vertex, []):
            if neighbor not in visited:
                if dfs(neighbor, vertex):  # vertex — родитель для neighbor
                    return True
            elif neighbor != parent:
                # Посетили вершину, которая не родитель — цикл!
                return True

        return False

    # Запускаем DFS из каждой непосещённой вершины
    # (граф может быть несвязным)
    for vertex in graph:
        if vertex not in visited:
            if dfs(vertex, -1):
                return True

    return False


def has_cycle_directed(graph: dict[int, list[int]]) -> bool:
    """
    Проверка наличия цикла в ОРИЕНТИРОВАННОМ графе через DFS.
    Частота на интервью: ★★★ (часто в контексте Course Schedule)

    Идея: используем "три цвета" для вершин:
    - WHITE (не посещена): ещё не начали обработку
    - GRAY (в процессе): начали DFS, но не завершили (вершина в текущем пути)
    - BLACK (завершена): полностью обработана

    Если встретили GRAY вершину — значит нашли цикл (обратное ребро).

    Время: O(V + E)
    Память: O(V)
    """
    WHITE, GRAY, BLACK = 0, 1, 2
    color = {v: WHITE for v in graph}

    def dfs(vertex: int) -> bool:
        color[vertex] = GRAY  # Начинаем обработку

        for neighbor in graph.get(vertex, []):
            if neighbor not in color:
                color[neighbor] = WHITE

            if color[neighbor] == GRAY:
                # Нашли вершину в текущем пути — цикл!
                return True

            if color[neighbor] == WHITE:
                if dfs(neighbor):
                    return True

        color[vertex] = BLACK  # Завершили обработку
        return False

    for vertex in graph:
        if color.get(vertex, WHITE) == WHITE:
            if dfs(vertex):
                return True

    return False


def connected_components(graph: dict[int, list[int]]) -> list[list[int]]:
    """
    Поиск компонент связности в неориентированном графе.
    Частота на интервью: ★★☆

    Компонента связности — максимальное подмножество вершин,
    где между любыми двумя вершинами есть путь.

    Алгоритм: запускаем DFS из каждой непосещённой вершины.
    Каждый запуск находит одну компоненту.

    Время: O(V + E)
    Память: O(V)
    """
    visited = set()
    components = []

    def dfs(vertex: int, component: list[int]) -> None:
        visited.add(vertex)
        component.append(vertex)

        for neighbor in graph.get(vertex, []):
            if neighbor not in visited:
                dfs(neighbor, component)

    for vertex in graph:
        if vertex not in visited:
            component = []
            dfs(vertex, component)
            components.append(component)

    return components


# ============================================================================
# BFS ДЛЯ МАТРИЦЫ (сетки) — очень частый паттерн на интервью!
# ============================================================================

def bfs_matrix(
    grid: list[list[int]],
    start: tuple[int, int]
) -> list[tuple[int, int]]:
    """
    BFS обход матрицы (сетки) — паттерн для "островов", "лабиринтов" и т.д.
    Частота на интервью: ★★★

    Особенности работы с матрицей:
    - Вершина — это клетка (row, col)
    - Соседи — 4 направления (вверх, вниз, влево, вправо)
    - Нужно проверять границы матрицы

    Время: O(rows * cols)
    Память: O(rows * cols)
    """
    if not grid or not grid[0]:
        return []

    rows, cols = len(grid), len(grid[0])
    row, col = start

    if not (0 <= row < rows and 0 <= col < cols):
        return []

    # 4 направления: вверх, вниз, влево, вправо
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    visited = set()
    queue = deque([start])
    visited.add(start)
    result = []

    while queue:
        r, c = queue.popleft()
        result.append((r, c))

        for dr, dc in directions:
            nr, nc = r + dr, c + dc

            # Проверяем границы и что клетка не посещена
            if (0 <= nr < rows and
                0 <= nc < cols and
                (nr, nc) not in visited and
                grid[nr][nc] == 1):  # Предполагаем, что 1 — проходимая клетка

                visited.add((nr, nc))
                queue.append((nr, nc))

    return result


# ============================================================================
# ПОСТРОЕНИЕ ГРАФА ИЗ СПИСКА РЁБЕР
# ============================================================================

def build_graph(
    edges: list[tuple[int, int]],
    directed: bool = False
) -> dict[int, list[int]]:
    """
    Построение списка смежности из списка рёбер.

    Args:
        edges: список пар (u, v) — рёбер графа
        directed: True для ориентированного графа

    Returns:
        Словарь {вершина: [список соседей]}
    """
    from collections import defaultdict

    graph = defaultdict(list)

    for u, v in edges:
        graph[u].append(v)
        if not directed:
            graph[v].append(u)  # Для неориентированного — добавляем обратное ребро

    return dict(graph)


# ============================================================================
# ТЕСТЫ
# ============================================================================

if __name__ == "__main__":
    # Тестовый граф (неориентированный):
    #     0 --- 1
    #     |     |
    #     2 --- 3 --- 4
    #
    graph = {
        0: [1, 2],
        1: [0, 3],
        2: [0, 3],
        3: [1, 2, 4],
        4: [3]
    }

    # Тест BFS
    bfs_result = bfs(graph, 0)
    print(f"BFS от 0: {bfs_result}")
    assert set(bfs_result) == {0, 1, 2, 3, 4}, "BFS test failed"

    # Тест кратчайшего пути
    path = bfs_shortest_path(graph, 0, 4)
    print(f"Кратчайший путь 0 -> 4: {path}")
    assert path == [0, 1, 3, 4] or path == [0, 2, 3, 4], f"Shortest path test failed: {path}"

    # Тест DFS
    dfs_rec = dfs_recursive(graph, 0)
    dfs_iter = dfs_iterative(graph, 0)
    print(f"DFS рекурсивный от 0: {dfs_rec}")
    print(f"DFS итеративный от 0: {dfs_iter}")
    assert set(dfs_rec) == {0, 1, 2, 3, 4}, "DFS recursive test failed"
    assert set(dfs_iter) == {0, 1, 2, 3, 4}, "DFS iterative test failed"

    # Тест цикла в неориентированном графе (граф с циклом)
    assert has_cycle_undirected(graph) == True, "Cycle undirected test failed"

    # Граф без цикла (дерево)
    tree = {
        0: [1, 2],
        1: [0],
        2: [0, 3],
        3: [2]
    }
    assert has_cycle_undirected(tree) == False, "No cycle test failed"

    # Тест цикла в ориентированном графе
    directed_with_cycle = {
        0: [1],
        1: [2],
        2: [0]  # Цикл: 0 -> 1 -> 2 -> 0
    }
    assert has_cycle_directed(directed_with_cycle) == True, "Directed cycle test failed"

    directed_no_cycle = {
        0: [1, 2],
        1: [2],
        2: []
    }
    assert has_cycle_directed(directed_no_cycle) == False, "Directed no cycle test failed"

    # Тест компонент связности
    disconnected = {
        0: [1],
        1: [0],
        2: [3],
        3: [2],
        4: []
    }
    components = connected_components(disconnected)
    print(f"Компоненты связности: {components}")
    assert len(components) == 3, f"Components test failed: {components}"

    # Тест BFS на матрице
    grid = [
        [1, 1, 0, 0],
        [1, 1, 0, 1],
        [0, 0, 0, 1],
        [1, 1, 1, 1]
    ]
    matrix_bfs = bfs_matrix(grid, (0, 0))
    print(f"BFS на матрице от (0,0): {matrix_bfs}")
    assert len(matrix_bfs) == 4, f"Matrix BFS test failed: {matrix_bfs}"

    # Тест построения графа
    edges = [(0, 1), (0, 2), (1, 3), (2, 3)]
    built_graph = build_graph(edges, directed=False)
    print(f"Граф из рёбер: {built_graph}")
    assert 1 in built_graph[0] and 0 in built_graph[1], "Build graph test failed"

    print("\nВсе тесты пройдены!")

    # Демонстрация
    print("\n" + "=" * 60)
    print("ДЕМОНСТРАЦИЯ ОБХОДОВ")
    print("=" * 60)
    print(f"\nГраф: {graph}")
    print(f"\nBFS (обход в ширину): {bfs(graph, 0)}")
    print("  → Обходит по уровням: сначала все соседи, потом соседи соседей")
    print(f"\nDFS (обход в глубину): {dfs_recursive(graph, 0)}")
    print("  → Идёт вглубь до упора, потом возвращается")
