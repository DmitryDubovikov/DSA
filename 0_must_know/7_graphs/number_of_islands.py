# Number of Islands
# https://leetcode.com/problems/number-of-islands/
# Частота на интервью: ★★★ (очень часто — классика на графы, must know)
#
# Задача: дана 2D сетка из '1' (земля) и '0' (вода).
# Посчитать количество островов. Остров — это группа смежных '1',
# окружённая водой. Смежность — по горизонтали и вертикали (4 направления).
#
# Пример:
#   grid = [
#     ["1","1","0","0","0"],
#     ["1","1","0","0","0"],
#     ["0","0","1","0","0"],
#     ["0","0","0","1","1"]
#   ]
#   Output: 3  (три острова)
#
# ============================================================================
# КЛЮЧЕВАЯ ИДЕЯ
# ============================================================================
#
# Это задача на поиск КОМПОНЕНТ СВЯЗНОСТИ в графе!
#
# Граф неявный:
# - Вершины: клетки с '1' (земля)
# - Рёбра: соседние клетки (4 направления)
# - Каждый остров = одна компонента связности
#
# Алгоритм:
# 1. Перебираем все клетки сетки
# 2. Когда находим '1' — это новый остров, увеличиваем счётчик
# 3. Запускаем DFS/BFS, чтобы "затопить" весь остров (пометить посещённым)
# 4. Продолжаем поиск с шага 1
#
# ============================================================================
# ПОДХОДЫ К РЕШЕНИЮ
# ============================================================================
#
# 1. DFS рекурсивный — простой и интуитивный
# 2. DFS итеративный — избегает переполнения стека
# 3. BFS — обход "волной" от найденной клетки
# 4. Union-Find — альтернативный подход через DSU
#
# Все подходы имеют одинаковую сложность:
# Время: O(M × N) — посещаем каждую клетку один раз
# Память: O(M × N) — для рекурсии/очереди в худшем случае
#
# ============================================================================

from collections import deque
from typing import List


def num_islands_dfs(grid: List[List[str]]) -> int:
    """
    Решение через DFS (рекурсивный) — самый популярный подход на интервью.

    Идея "затопления" (flood fill):
    - Когда находим '1', запускаем DFS
    - DFS помечает все связанные '1' как посещённые (меняем на '0')
    - После DFS весь остров "затоплен"

    Время: O(M × N)
    Память: O(M × N) — в худшем случае для стека рекурсии
            (когда весь остров — один длинный змееобразный путь)
    """
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])
    count = 0

    def dfs(r: int, c: int) -> None:
        """
        Рекурсивно "затопляем" остров, начиная с клетки (r, c).
        Меняем '1' на '0', чтобы не посещать повторно.
        """
        # Базовый случай: выход за границы или вода
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == '0':
            return

        # Помечаем как посещённую (затапливаем)
        grid[r][c] = '0'

        # Рекурсивно обходим 4 соседа
        dfs(r + 1, c)  # вниз
        dfs(r - 1, c)  # вверх
        dfs(r, c + 1)  # вправо
        dfs(r, c - 1)  # влево

    # Перебираем все клетки
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                # Нашли новый остров!
                count += 1
                # Затапливаем его полностью
                dfs(r, c)

    return count


def num_islands_bfs(grid: List[List[str]]) -> int:
    """
    Решение через BFS — обход "волной".

    Когда находим '1', добавляем в очередь и обходим весь остров
    по уровням (волнами).

    Время: O(M × N)
    Память: O(min(M, N)) — очередь содержит не более min(M, N) элементов
            (диагональ сетки)

    BFS vs DFS:
    - BFS использует меньше памяти в среднем случае
    - DFS проще в реализации (рекурсия)
    - Оба дают одинаковый результат
    """
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])
    count = 0

    # 4 направления: вверх, вниз, влево, вправо
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    def bfs(start_r: int, start_c: int) -> None:
        """BFS обход острова, начиная с (start_r, start_c)."""
        queue = deque([(start_r, start_c)])
        grid[start_r][start_c] = '0'  # Помечаем сразу!

        while queue:
            r, c = queue.popleft()

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                # Проверяем границы и что это земля
                if (0 <= nr < rows and
                    0 <= nc < cols and
                    grid[nr][nc] == '1'):

                    grid[nr][nc] = '0'  # Помечаем ДО добавления в очередь
                    queue.append((nr, nc))

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                count += 1
                bfs(r, c)

    return count


def num_islands_dfs_iterative(grid: List[List[str]]) -> int:
    """
    DFS итеративный — через явный стек.

    Преимущество: не зависит от лимита рекурсии Python.
    Полезно для очень больших сеток.

    Время: O(M × N)
    Память: O(M × N) — для стека в худшем случае
    """
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])
    count = 0
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                count += 1

                # Итеративный DFS со стеком
                stack = [(r, c)]
                grid[r][c] = '0'

                while stack:
                    curr_r, curr_c = stack.pop()

                    for dr, dc in directions:
                        nr, nc = curr_r + dr, curr_c + dc

                        if (0 <= nr < rows and
                            0 <= nc < cols and
                            grid[nr][nc] == '1'):

                            grid[nr][nc] = '0'
                            stack.append((nr, nc))

    return count


def num_islands_no_modify(grid: List[List[str]]) -> int:
    """
    Решение БЕЗ модификации исходной сетки.

    На интервью могут спросить: "А если нельзя менять входные данные?"

    Используем отдельное множество visited вместо изменения grid.

    Время: O(M × N)
    Память: O(M × N) — для visited
    """
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])
    visited = set()
    count = 0
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    def dfs(r: int, c: int) -> None:
        if (r < 0 or r >= rows or
            c < 0 or c >= cols or
            (r, c) in visited or
            grid[r][c] == '0'):
            return

        visited.add((r, c))

        for dr, dc in directions:
            dfs(r + dr, c + dc)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1' and (r, c) not in visited:
                count += 1
                dfs(r, c)

    return count


# ============================================================================
# UNION-FIND (DISJOINT SET UNION) — АЛЬТЕРНАТИВНЫЙ ПОДХОД
# ============================================================================
#
# Union-Find полезен, когда:
# - Нужно динамически добавлять/удалять связи
# - Нужно быстро проверять, связаны ли две вершины
# - Частота на интервью: ★★☆
#
# ============================================================================

class UnionFind:
    """
    Структура данных Union-Find (Disjoint Set Union) с оптимизациями:
    - Path compression (сжатие путей)
    - Union by rank (объединение по рангу)

    Время операций: почти O(1) — амортизированно O(α(n)), где α — функция Аккермана
    """

    def __init__(self, n: int):
        self.parent = list(range(n))  # Каждый элемент — свой родитель
        self.rank = [0] * n           # Ранг для балансировки
        self.count = n                # Количество компонент

    def find(self, x: int) -> int:
        """Найти корень компоненты с path compression."""
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # Сжатие пути
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        """
        Объединить компоненты x и y.
        Возвращает True, если компоненты были разными.
        """
        root_x, root_y = self.find(x), self.find(y)

        if root_x == root_y:
            return False  # Уже в одной компоненте

        # Union by rank: меньшее дерево присоединяем к большему
        if self.rank[root_x] < self.rank[root_y]:
            root_x, root_y = root_y, root_x

        self.parent[root_y] = root_x

        if self.rank[root_x] == self.rank[root_y]:
            self.rank[root_x] += 1

        self.count -= 1
        return True


def num_islands_union_find(grid: List[List[str]]) -> int:
    """
    Решение через Union-Find.

    Идея:
    1. Каждую клетку '1' рассматриваем как отдельный элемент
    2. Объединяем соседние клетки '1'
    3. Количество островов = количество компонент

    Время: O(M × N × α(M × N)) ≈ O(M × N)
    Память: O(M × N)

    Когда Union-Find лучше:
    - Динамические запросы (добавление/удаление земли)
    - Нужно отвечать на запросы "в одном ли острове клетки A и B?"
    """
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])

    # Функция для преобразования (row, col) -> индекс
    def cell_to_index(r: int, c: int) -> int:
        return r * cols + c

    # Считаем количество клеток с землёй
    land_count = sum(1 for r in range(rows) for c in range(cols) if grid[r][c] == '1')

    if land_count == 0:
        return 0

    uf = UnionFind(rows * cols)
    # Устанавливаем начальное количество компонент = количество клеток земли
    uf.count = land_count

    directions = [(0, 1), (1, 0)]  # Только вправо и вниз (чтобы не дублировать)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    if (0 <= nr < rows and
                        0 <= nc < cols and
                        grid[nr][nc] == '1'):

                        uf.union(cell_to_index(r, c), cell_to_index(nr, nc))

    return uf.count


# ============================================================================
# ВАРИАЦИИ ЗАДАЧИ (часто спрашивают как follow-up)
# ============================================================================

def max_area_of_island(grid: List[List[int]]) -> int:
    """
    Max Area of Island (LeetCode 695)
    Частота на интервью: ★★★

    Найти площадь (количество клеток) самого большого острова.

    Время: O(M × N)
    Память: O(M × N)
    """
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])
    max_area = 0

    def dfs(r: int, c: int) -> int:
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == 0:
            return 0

        grid[r][c] = 0  # Помечаем как посещённую
        area = 1  # Текущая клетка

        # Рекурсивно считаем площадь соседей
        area += dfs(r + 1, c)
        area += dfs(r - 1, c)
        area += dfs(r, c + 1)
        area += dfs(r, c - 1)

        return area

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                max_area = max(max_area, dfs(r, c))

    return max_area


def island_perimeter(grid: List[List[int]]) -> int:
    """
    Island Perimeter (LeetCode 463)
    Частота на интервью: ★★☆

    Посчитать периметр острова (есть ровно один остров).

    Идея: каждая клетка земли добавляет 4 к периметру,
    но каждая граница с другой землёй уменьшает на 2
    (по 1 с каждой стороны).

    Время: O(M × N)
    Память: O(1)
    """
    if not grid or not grid[0]:
        return 0

    rows, cols = len(grid), len(grid[0])
    perimeter = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                perimeter += 4  # Каждая клетка добавляет 4 стороны

                # Проверяем соседей — каждая общая граница -2
                if r > 0 and grid[r - 1][c] == 1:
                    perimeter -= 2  # Верхний сосед
                if c > 0 and grid[r][c - 1] == 1:
                    perimeter -= 2  # Левый сосед

    return perimeter


def surrounded_regions(board: List[List[str]]) -> None:
    """
    Surrounded Regions (LeetCode 130)
    Частота на интервью: ★★☆

    Заменить все 'O', окружённые 'X', на 'X'.
    'O' на границе и связанные с границей — не окружены.

    Идея: инвертируем задачу!
    1. Находим все 'O' на границе и помечаем их (и связанные) как "безопасные"
    2. Все оставшиеся 'O' — окружены, заменяем на 'X'
    3. Восстанавливаем "безопасные" обратно в 'O'

    Время: O(M × N)
    Память: O(M × N)
    """
    if not board or not board[0]:
        return

    rows, cols = len(board), len(board[0])

    def dfs(r: int, c: int) -> None:
        """Помечаем 'O' как безопасную (временно как 'S')."""
        if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != 'O':
            return

        board[r][c] = 'S'  # Safe — временная метка

        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    # Шаг 1: помечаем 'O' на границах как безопасные
    for r in range(rows):
        dfs(r, 0)         # Левая граница
        dfs(r, cols - 1)  # Правая граница

    for c in range(cols):
        dfs(0, c)         # Верхняя граница
        dfs(rows - 1, c)  # Нижняя граница

    # Шаг 2 и 3: заменяем все 'O' -> 'X', все 'S' -> 'O'
    for r in range(rows):
        for c in range(cols):
            if board[r][c] == 'O':
                board[r][c] = 'X'  # Окружённые
            elif board[r][c] == 'S':
                board[r][c] = 'O'  # Безопасные


# ============================================================================
# ТЕСТЫ
# ============================================================================

if __name__ == "__main__":
    # Тест 1: базовый случай
    grid1 = [
        ["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"]
    ]
    # Копируем для каждого теста, так как функции модифицируют grid
    import copy

    assert num_islands_dfs(copy.deepcopy(grid1)) == 3, "DFS test failed"
    assert num_islands_bfs(copy.deepcopy(grid1)) == 3, "BFS test failed"
    assert num_islands_dfs_iterative(copy.deepcopy(grid1)) == 3, "Iterative DFS test failed"
    assert num_islands_no_modify(copy.deepcopy(grid1)) == 3, "No modify test failed"
    assert num_islands_union_find(copy.deepcopy(grid1)) == 3, "Union-Find test failed"

    # Тест 2: один остров
    grid2 = [
        ["1", "1", "1"],
        ["1", "1", "1"]
    ]
    assert num_islands_dfs(copy.deepcopy(grid2)) == 1, "Single island test failed"

    # Тест 3: все вода
    grid3 = [
        ["0", "0", "0"],
        ["0", "0", "0"]
    ]
    assert num_islands_dfs(copy.deepcopy(grid3)) == 0, "No islands test failed"

    # Тест 4: каждая клетка — остров
    grid4 = [
        ["1", "0", "1"],
        ["0", "1", "0"],
        ["1", "0", "1"]
    ]
    assert num_islands_dfs(copy.deepcopy(grid4)) == 5, "Multiple islands test failed"

    # Тест Max Area of Island
    grid5 = [
        [0, 0, 1, 0, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 1, 0, 0],
        [1, 1, 0, 0, 0]
    ]
    assert max_area_of_island(copy.deepcopy(grid5)) == 5, "Max area test failed"

    # Тест Island Perimeter
    grid6 = [
        [0, 1, 0, 0],
        [1, 1, 1, 0],
        [0, 1, 0, 0],
        [1, 1, 0, 0]
    ]
    assert island_perimeter(grid6) == 16, "Perimeter test failed"

    # Тест Surrounded Regions
    board = [
        ["X", "X", "X", "X"],
        ["X", "O", "O", "X"],
        ["X", "X", "O", "X"],
        ["X", "O", "X", "X"]
    ]
    surrounded_regions(board)
    expected = [
        ["X", "X", "X", "X"],
        ["X", "X", "X", "X"],
        ["X", "X", "X", "X"],
        ["X", "O", "X", "X"]
    ]
    assert board == expected, f"Surrounded regions test failed: {board}"

    print("Все тесты пройдены!")

    # Демонстрация
    print("\n" + "=" * 60)
    print("ДЕМОНСТРАЦИЯ")
    print("=" * 60)

    demo_grid = [
        ["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"]
    ]
    print("\nСетка:")
    for row in demo_grid:
        print("  " + " ".join(row))

    print(f"\nКоличество островов: {num_islands_dfs(copy.deepcopy(demo_grid))}")
    print("\nОстров 1: левый верхний угол (4 клетки)")
    print("Остров 2: центр (1 клетка)")
    print("Остров 3: правый нижний угол (2 клетки)")
