# DFS / BFS Tree Traversal
# Частота на интервью: ★★★ (очень часто — базовые алгоритмы, must know)
#
# Обходы деревьев — фундамент для понимания работы с деревьями.
# Почти каждая задача на деревья требует того или иного обхода.
#
# ============================================================================
# DFS (Depth-First Search) — Поиск в глубину
# ============================================================================
# Три варианта обхода отличаются МОМЕНТОМ обработки узла:
#
# 1. Inorder (in = внутри):    LEFT → NODE → RIGHT
#    - Для BST даёт отсортированный порядок!
#    - Применение: валидация BST, k-th smallest элемент
#
# 2. Preorder (pre = до):      NODE → LEFT → RIGHT
#    - Корень обрабатывается ПЕРВЫМ
#    - Применение: копирование/сериализация дерева, построение дерева
#
# 3. Postorder (post = после): LEFT → RIGHT → NODE
#    - Корень обрабатывается ПОСЛЕДНИМ
#    - Применение: удаление дерева, вычисление размера поддеревьев
#
# Визуализация для дерева:
#        1
#       / \
#      2   3
#     / \
#    4   5
#
# Inorder:   4 → 2 → 5 → 1 → 3  (left-root-right)
# Preorder:  1 → 2 → 4 → 5 → 3  (root-left-right)
# Postorder: 4 → 5 → 2 → 3 → 1  (left-right-root)
#
# ============================================================================
# BFS (Breadth-First Search) — Поиск в ширину
# ============================================================================
# Обходим дерево УРОВЕНЬ за УРОВНЕМ (слева направо).
# Используем очередь (Queue) для хранения узлов текущего уровня.
#
# Для того же дерева: 1 → 2 → 3 → 4 → 5
#
# Применение: поиск кратчайшего пути, level order traversal,
#             zigzag traversal, правый вид дерева
#
# ============================================================================

from collections import deque
from typing import Optional


class TreeNode:
    """Узел бинарного дерева."""
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ============================================================================
# INORDER TRAVERSAL (LEFT → NODE → RIGHT)
# ============================================================================

def inorder_traversal(root: Optional[TreeNode]) -> list[int]:
    """
    Inorder обход: левое поддерево → корень → правое поддерево.

    Для BST даёт элементы в отсортированном порядке!

    Время: O(n) — посещаем каждый узел ровно один раз
    Память: O(h) — глубина рекурсии, где h = высота дерева
            В худшем случае (скошенное дерево): O(n)
            В лучшем случае (сбалансированное): O(log n)
    """
    result = []

    def dfs(node: Optional[TreeNode]) -> None:
        if not node:
            return

        dfs(node.left)       # 1. Сначала левое поддерево
        result.append(node.val)  # 2. Затем текущий узел
        dfs(node.right)      # 3. Затем правое поддерево

    dfs(root)
    return result


def inorder_iterative(root: Optional[TreeNode]) -> list[int]:
    """
    Итеративный inorder обход с использованием стека.

    Важно знать для интервью — показывает понимание работы стека вызовов.

    Идея: имитируем рекурсию вручную через стек.
    - Идём влево насколько можно, добавляя узлы в стек
    - Когда дошли до None — забираем из стека, обрабатываем, идём вправо

    Время: O(n)
    Память: O(h)
    """
    result = []
    stack = []
    curr = root

    while curr or stack:
        # Идём максимально влево, сохраняя путь в стеке
        while curr:
            stack.append(curr)
            curr = curr.left

        # Достали узел без левого потомка — обрабатываем
        curr = stack.pop()
        result.append(curr.val)

        # Переходим к правому поддереву
        curr = curr.right

    return result


# ============================================================================
# PREORDER TRAVERSAL (NODE → LEFT → RIGHT)
# ============================================================================

def preorder_traversal(root: Optional[TreeNode]) -> list[int]:
    """
    Preorder обход: корень → левое поддерево → правое поддерево.

    Корень всегда первый! Используется для сериализации/копирования.

    Время: O(n)
    Память: O(h)
    """
    result = []

    def dfs(node: Optional[TreeNode]) -> None:
        if not node:
            return

        result.append(node.val)  # 1. Сначала текущий узел
        dfs(node.left)       # 2. Затем левое поддерево
        dfs(node.right)      # 3. Затем правое поддерево

    dfs(root)
    return result


def preorder_iterative(root: Optional[TreeNode]) -> list[int]:
    """
    Итеративный preorder обход.

    Проще итеративного inorder: просто кладём в стек right, потом left
    (в обратном порядке, чтобы left обработался первым).

    Время: O(n)
    Память: O(h)
    """
    if not root:
        return []

    result = []
    stack = [root]

    while stack:
        node = stack.pop()
        result.append(node.val)

        # Сначала right, потом left — чтобы left оказался на вершине стека
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

    return result


# ============================================================================
# POSTORDER TRAVERSAL (LEFT → RIGHT → NODE)
# ============================================================================

def postorder_traversal(root: Optional[TreeNode]) -> list[int]:
    """
    Postorder обход: левое поддерево → правое поддерево → корень.

    Корень всегда последний! Используется для удаления/подсчёта.

    Время: O(n)
    Память: O(h)
    """
    result = []

    def dfs(node: Optional[TreeNode]) -> None:
        if not node:
            return

        dfs(node.left)       # 1. Сначала левое поддерево
        dfs(node.right)      # 2. Затем правое поддерево
        result.append(node.val)  # 3. Затем текущий узел

    dfs(root)
    return result


def postorder_iterative(root: Optional[TreeNode]) -> list[int]:
    """
    Итеративный postorder — самый хитрый из трёх!

    Трюк: Postorder = reverse(modified Preorder)

    Preorder: NODE → LEFT → RIGHT
    Modified: NODE → RIGHT → LEFT (просто меняем порядок детей)
    Reverse:  LEFT → RIGHT → NODE = Postorder!

    Время: O(n)
    Память: O(h)
    """
    if not root:
        return []

    result = []
    stack = [root]

    while stack:
        node = stack.pop()
        result.append(node.val)

        # Обратный порядок от preorder: сначала left, потом right
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)

    # Разворачиваем результат
    return result[::-1]


# ============================================================================
# BFS / LEVEL ORDER TRAVERSAL
# https://leetcode.com/problems/binary-tree-level-order-traversal/
# ============================================================================

def level_order(root: Optional[TreeNode]) -> list[list[int]]:
    """
    Level Order обход: обходим дерево уровень за уровнем.

    Возвращает список списков, где каждый внутренний список —
    значения узлов на одном уровне.

    Пример для дерева:
           3
          / \
         9  20
           /  \
          15   7

    Результат: [[3], [9, 20], [15, 7]]

    Алгоритм:
    1. Используем очередь (deque для O(1) операций с обоих концов)
    2. На каждой итерации обрабатываем все узлы текущего уровня
    3. Добавляем их детей в очередь для следующего уровня

    Время: O(n) — каждый узел посещается ровно один раз
    Память: O(w) — где w = максимальная ширина дерева
            В худшем случае (полное дерево): O(n/2) = O(n)
    """
    if not root:
        return []

    result = []
    queue = deque([root])

    while queue:
        level_size = len(queue)  # Количество узлов на текущем уровне
        level_values = []

        # Обрабатываем все узлы текущего уровня
        for _ in range(level_size):
            node = queue.popleft()
            level_values.append(node.val)

            # Добавляем детей для следующего уровня
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        result.append(level_values)

    return result


# ============================================================================
# ПОЛЕЗНЫЕ ВАРИАЦИИ (часто на интервью)
# ============================================================================

def level_order_bottom(root: Optional[TreeNode]) -> list[list[int]]:
    """
    Binary Tree Level Order Traversal II (LeetCode 107)
    Частота: ★★☆

    То же самое, но снизу вверх.

    Тривиально: просто разворачиваем результат level_order.
    """
    return level_order(root)[::-1]


def zigzag_level_order(root: Optional[TreeNode]) -> list[list[int]]:
    """
    Binary Tree Zigzag Level Order Traversal (LeetCode 103)
    Частота: ★★★

    Зигзагообразный обход: чередуем направление на каждом уровне.
    Уровень 0: слева направо
    Уровень 1: справа налево
    Уровень 2: слева направо
    и т.д.

    Пример:
           3
          / \
         9  20
           /  \
          15   7

    Результат: [[3], [20, 9], [15, 7]]

    Идея: обычный level order, но на нечётных уровнях разворачиваем.

    Время: O(n)
    Память: O(w)
    """
    if not root:
        return []

    result = []
    queue = deque([root])
    left_to_right = True  # Флаг направления

    while queue:
        level_size = len(queue)
        level_values = deque()  # Используем deque для O(1) вставки с обоих концов

        for _ in range(level_size):
            node = queue.popleft()

            # Добавляем в нужном направлении
            if left_to_right:
                level_values.append(node.val)     # Вправо
            else:
                level_values.appendleft(node.val)  # Влево

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        result.append(list(level_values))
        left_to_right = not left_to_right  # Меняем направление

    return result


def right_side_view(root: Optional[TreeNode]) -> list[int]:
    """
    Binary Tree Right Side View (LeetCode 199)
    Частота: ★★★

    Вернуть значения узлов, видимых справа (последний на каждом уровне).

    Пример:
           1
          / \
         2   3
          \   \
           5   4

    Результат: [1, 3, 4] — справа видны 1, 3, 4

    Идея: level order, берём последний элемент каждого уровня.

    Время: O(n)
    Память: O(w)
    """
    if not root:
        return []

    result = []
    queue = deque([root])

    while queue:
        level_size = len(queue)

        for i in range(level_size):
            node = queue.popleft()

            # Последний элемент уровня — это "правый вид"
            if i == level_size - 1:
                result.append(node.val)

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

    return result


# ============================================================================
# DFS vs BFS — КОГДА ЧТО ИСПОЛЬЗОВАТЬ
# ============================================================================
#
# DFS (рекурсия/стек):
# + Меньше памяти для глубоких узких деревьев
# + Естественен для задач с поддеревьями
# + Проще реализовать рекурсивно
# - Может переполнить стек на очень глубоких деревьях
#
# BFS (очередь):
# + Найдёт кратчайший путь (по рёбрам)
# + Обрабатывает уровень за уровнем
# + Не переполняет стек
# - Больше памяти для широких деревьев
#
# ============================================================================


# ============================================================================
# ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ ДЛЯ ТЕСТИРОВАНИЯ
# ============================================================================

def build_tree(values: list) -> Optional[TreeNode]:
    """
    Строит дерево из списка в level-order формате.
    None означает отсутствие узла.

    Пример: [1, 2, 3, None, 4] создаёт:
           1
          / \
         2   3
          \
           4
    """
    if not values:
        return None

    root = TreeNode(values[0])
    queue = deque([root])
    i = 1

    while queue and i < len(values):
        node = queue.popleft()

        # Левый потомок
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1

        # Правый потомок
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1

    return root


# Tests
if __name__ == "__main__":
    # Создаём тестовое дерево:
    #        1
    #       / \
    #      2   3
    #     / \
    #    4   5
    root = build_tree([1, 2, 3, 4, 5])

    # Тесты DFS обходов
    assert inorder_traversal(root) == [4, 2, 5, 1, 3], "Inorder failed"
    assert inorder_iterative(root) == [4, 2, 5, 1, 3], "Inorder iterative failed"

    assert preorder_traversal(root) == [1, 2, 4, 5, 3], "Preorder failed"
    assert preorder_iterative(root) == [1, 2, 4, 5, 3], "Preorder iterative failed"

    assert postorder_traversal(root) == [4, 5, 2, 3, 1], "Postorder failed"
    assert postorder_iterative(root) == [4, 5, 2, 3, 1], "Postorder iterative failed"

    # Тесты BFS
    assert level_order(root) == [[1], [2, 3], [4, 5]], "Level order failed"

    # Тесты вариаций
    root2 = build_tree([3, 9, 20, None, None, 15, 7])
    assert level_order(root2) == [[3], [9, 20], [15, 7]], "Level order test 2 failed"
    assert zigzag_level_order(root2) == [[3], [20, 9], [15, 7]], "Zigzag failed"

    root3 = build_tree([1, 2, 3, None, 5, None, 4])
    assert right_side_view(root3) == [1, 3, 4], "Right side view failed"

    # Edge cases
    assert inorder_traversal(None) == [], "Empty tree inorder failed"
    assert level_order(None) == [], "Empty tree level order failed"

    single = TreeNode(1)
    assert inorder_traversal(single) == [1], "Single node failed"

    print("Все тесты пройдены!")

    # Демонстрация
    print("\n--- Демонстрация на дереве ---")
    print("       1")
    print("      / \\")
    print("     2   3")
    print("    / \\")
    print("   4   5")
    print()
    print(f"Inorder (LEFT-NODE-RIGHT):   {inorder_traversal(root)}")
    print(f"Preorder (NODE-LEFT-RIGHT):  {preorder_traversal(root)}")
    print(f"Postorder (LEFT-RIGHT-NODE): {postorder_traversal(root)}")
    print(f"Level Order (BFS):           {level_order(root)}")
