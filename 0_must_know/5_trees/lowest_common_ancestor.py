# Lowest Common Ancestor of a Binary Tree
# https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/
# Частота на интервью: ★★★ (очень часто — одна из самых популярных задач на деревья)
#
# Задача: Найти наименьшего общего предка (LCA) двух узлов p и q.
#
# LCA — это самый глубокий узел, который является предком И для p, И для q.
# Узел может быть предком самого себя!
#
# Пример:
#            3
#          /   \
#         5     1
#        / \   / \
#       6   2 0   8
#          / \
#         7   4
#
# LCA(5, 1) = 3  (оба под 3)
# LCA(5, 4) = 5  (4 в поддереве 5, а 5 — предок самого себя)
# LCA(6, 4) = 5  (оба в левом поддереве под 5)
#
# ============================================================================
# КЛЮЧЕВАЯ ИДЕЯ
# ============================================================================
# Используем рекурсивный DFS с "всплытием" информации снизу вверх.
#
# Для каждого узла:
# 1. Если узел равен p или q — возвращаем этот узел (нашли один из искомых)
# 2. Рекурсивно ищем в левом и правом поддеревьях
# 3. Если оба поддерева вернули не-None — текущий узел и есть LCA
# 4. Если только одно вернуло не-None — возвращаем его (LCA выше или это он)
#
# ПОЧЕМУ ЭТО РАБОТАЕТ:
# - Если p и q в разных поддеревьях — их общий предок это текущий узел
# - Если оба в одном поддереве — LCA "всплывёт" оттуда
# - Если один является предком другого — он и вернётся как LCA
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
# ОСНОВНОЕ РЕШЕНИЕ: РЕКУРСИВНЫЙ DFS
# ============================================================================

def lowest_common_ancestor(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    """
    Находит наименьшего общего предка для обычного бинарного дерева.

    Алгоритм:
    1. База: если дошли до None или нашли p/q — возвращаем текущий узел
    2. Рекурсивно ищем в левом и правом поддеревьях
    3. Анализируем результаты:
       - Оба не-None → текущий узел — LCA
       - Один не-None → возвращаем его (LCA в том поддереве)
       - Оба None → возвращаем None (p и q не в этом поддереве)

    Время: O(n) — в худшем случае посещаем все узлы
    Память: O(h) — глубина рекурсии

    Это КАНОНИЧЕСКОЕ решение для интервью!
    """
    # База 1: дошли до конца ветки
    if not root:
        return None

    # База 2: нашли один из искомых узлов
    # Возвращаем его — либо это сам LCA, либо информация "всплывёт" выше
    if root == p or root == q:
        return root

    # Рекурсивно ищем в поддеревьях
    left_result = lowest_common_ancestor(root.left, p, q)
    right_result = lowest_common_ancestor(root.right, p, q)

    # Анализируем результаты:

    # Случай 1: p и q в разных поддеревьях → текущий узел — LCA
    if left_result and right_result:
        return root

    # Случай 2: оба в левом поддереве (или один является предком другого)
    # Случай 3: оба в правом поддереве (или один является предком другого)
    return left_result if left_result else right_result


# ============================================================================
# ВАРИАЦИЯ: LCA для Binary Search Tree (BST)
# https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/
# ============================================================================

def lowest_common_ancestor_bst(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    """
    LCA для BST — можно использовать свойства BST для оптимизации!
    Частота: ★★★

    В BST: левое поддерево < корень < правое поддерево.

    Идея:
    - Если оба значения меньше корня → LCA в левом поддереве
    - Если оба больше корня → LCA в правом поддереве
    - Иначе (один меньше, другой больше, или один равен) → корень и есть LCA

    Время: O(h) — идём по одному пути от корня!
    Память: O(1) итеративно или O(h) рекурсивно
    """
    current = root

    while current:
        # Оба меньше — идём влево
        if p.val < current.val and q.val < current.val:
            current = current.left
        # Оба больше — идём вправо
        elif p.val > current.val and q.val > current.val:
            current = current.right
        # Нашли точку разделения — это LCA
        else:
            return current

    return None  # Не должны сюда дойти


def lowest_common_ancestor_bst_recursive(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    """
    Рекурсивная версия LCA для BST.

    Время: O(h)
    Память: O(h)
    """
    if not root:
        return None

    # Оба в левом поддереве
    if p.val < root.val and q.val < root.val:
        return lowest_common_ancestor_bst_recursive(root.left, p, q)

    # Оба в правом поддереве
    if p.val > root.val and q.val > root.val:
        return lowest_common_ancestor_bst_recursive(root.right, p, q)

    # Точка разделения — это LCA
    return root


# ============================================================================
# АЛЬТЕРНАТИВНОЕ РЕШЕНИЕ: С СОХРАНЕНИЕМ ПУТЕЙ
# ============================================================================

def lowest_common_ancestor_with_paths(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    """
    Альтернативный подход: найти пути от корня до p и q, затем сравнить.

    Полезно когда:
    1. Нужно также вернуть сами пути
    2. Есть ссылки на родителей (можно идти вверх)

    Алгоритм:
    1. Найти путь от корня до p
    2. Найти путь от корня до q
    3. Сравнить пути — последний общий узел и есть LCA

    Время: O(n)
    Память: O(n) — храним пути
    """
    def find_path(node: TreeNode, target: TreeNode, path: list) -> bool:
        """Находит путь от node до target, записывая узлы в path."""
        if not node:
            return False

        path.append(node)

        if node == target:
            return True

        # Ищем в поддеревьях
        if find_path(node.left, target, path) or find_path(node.right, target, path):
            return True

        # Не нашли — убираем из пути (backtrack)
        path.pop()
        return False

    path_p = []
    path_q = []

    find_path(root, p, path_p)
    find_path(root, q, path_q)

    # Находим последний общий узел в путях
    lca = None
    for node_p, node_q in zip(path_p, path_q):
        if node_p == node_q:
            lca = node_p
        else:
            break

    return lca


# ============================================================================
# ВАРИАЦИЯ: LCA с использованием родительских ссылок
# ============================================================================

def lowest_common_ancestor_with_parents(p: TreeNode, q: TreeNode) -> TreeNode:
    """
    LCA когда у узлов есть ссылки на родителей.
    Частота: ★★☆

    Это похоже на задачу "пересечение двух связных списков"!

    Алгоритм:
    1. Находим глубину p и q
    2. Поднимаем более глубокий узел до уровня другого
    3. Поднимаем оба одновременно пока не встретятся

    Или используем set для хранения предков.

    Время: O(h)
    Память: O(1) или O(h) для set-версии

    Примечание: предполагается, что у узлов есть атрибут parent
    """
    # Версия с set (проще для понимания)
    ancestors = set()

    # Собираем всех предков p
    current = p
    while current:
        ancestors.add(current)
        current = getattr(current, 'parent', None)

    # Поднимаемся от q, ищем первого общего предка
    current = q
    while current:
        if current in ancestors:
            return current
        current = getattr(current, 'parent', None)

    return None


# ============================================================================
# СВЯЗАННЫЕ ЗАДАЧИ
# ============================================================================

def find_distance(root: TreeNode, p: TreeNode, q: TreeNode) -> int:
    """
    Distance Between Two Nodes — расстояние между узлами.
    Частота: ★★☆

    Расстояние = количество рёбер между двумя узлами.

    Идея: distance(p, q) = distance(root, p) + distance(root, q) - 2 * distance(root, LCA)
    Или проще: distance(p, q) = depth(p from LCA) + depth(q from LCA)

    Время: O(n)
    Память: O(h)
    """
    def depth_from_node(node: TreeNode, target: TreeNode, d: int) -> int:
        """Находит глубину target относительно node."""
        if not node:
            return -1
        if node == target:
            return d
        left = depth_from_node(node.left, target, d + 1)
        if left != -1:
            return left
        return depth_from_node(node.right, target, d + 1)

    # Находим LCA
    lca = lowest_common_ancestor(root, p, q)

    # Расстояние = глубина p от LCA + глубина q от LCA
    return depth_from_node(lca, p, 0) + depth_from_node(lca, q, 0)


def validate_bst(root: Optional[TreeNode]) -> bool:
    """
    Validate Binary Search Tree (LeetCode 98)
    Частота: ★★★

    Проверить, является ли дерево валидным BST.

    Свойство BST: для КАЖДОГО узла все узлы слева < текущий < все справа.

    Важно: недостаточно проверять только непосредственных детей!
    Нужно проверять ВСЕ узлы в поддереве.

    Пример невалидного BST (локально выглядит валидным):
           5
          / \
         1   6
            / \
           3   7    ← 3 < 5, но находится справа от 5!

    Время: O(n)
    Память: O(h)
    """
    def is_valid(node: TreeNode, min_val: float, max_val: float) -> bool:
        if not node:
            return True

        # Текущий узел должен быть в допустимом диапазоне
        if node.val <= min_val or node.val >= max_val:
            return False

        # Для левого поддерева: max = текущий узел
        # Для правого поддерева: min = текущий узел
        return (is_valid(node.left, min_val, node.val) and
                is_valid(node.right, node.val, max_val))

    return is_valid(root, float('-inf'), float('inf'))


def kth_smallest_bst(root: TreeNode, k: int) -> int:
    """
    Kth Smallest Element in a BST (LeetCode 230)
    Частота: ★★★

    Найти k-й наименьший элемент в BST.

    Ключевое наблюдение: Inorder обход BST даёт отсортированный порядок!
    Значит, k-й элемент в inorder — это ответ.

    Время: O(h + k) — в лучшем случае не нужно обходить всё дерево
    Память: O(h)
    """
    count = 0
    result = None

    def inorder(node: TreeNode) -> None:
        nonlocal count, result

        if not node or result is not None:
            return

        # Левое поддерево (меньшие элементы)
        inorder(node.left)

        # Текущий узел
        count += 1
        if count == k:
            result = node.val
            return

        # Правое поддерево (большие элементы)
        inorder(node.right)

    inorder(root)
    return result


def construct_bst_from_preorder(preorder: list[int]) -> Optional[TreeNode]:
    """
    Construct Binary Search Tree from Preorder Traversal (LeetCode 1008)
    Частота: ★★☆

    Построить BST из preorder обхода.

    В preorder: первый элемент — корень.
    Все элементы меньше корня — левое поддерево.
    Все элементы больше корня — правое поддерево.

    Время: O(n)
    Память: O(h)
    """
    if not preorder:
        return None

    idx = [0]  # Используем список для mutable reference

    def build(min_val: float, max_val: float) -> Optional[TreeNode]:
        if idx[0] >= len(preorder):
            return None

        val = preorder[idx[0]]

        # Текущее значение не подходит под ограничения
        if val < min_val or val > max_val:
            return None

        # Создаём узел и двигаем индекс
        node = TreeNode(val)
        idx[0] += 1

        # Левое поддерево: значения в диапазоне (min_val, val)
        node.left = build(min_val, val)

        # Правое поддерево: значения в диапазоне (val, max_val)
        node.right = build(val, max_val)

        return node

    return build(float('-inf'), float('inf'))


# ============================================================================
# ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ ДЛЯ ТЕСТИРОВАНИЯ
# ============================================================================

def build_tree(values: list) -> Optional[TreeNode]:
    """Строит дерево из списка в level-order формате."""
    if not values:
        return None

    root = TreeNode(values[0])
    queue = deque([root])
    i = 1

    while queue and i < len(values):
        node = queue.popleft()

        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1

        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1

    return root


def find_node(root: TreeNode, val: int) -> Optional[TreeNode]:
    """Находит узел по значению (для тестирования)."""
    if not root:
        return None
    if root.val == val:
        return root
    left = find_node(root.left, val)
    if left:
        return left
    return find_node(root.right, val)


# Tests
if __name__ == "__main__":
    # Создаём тестовое дерево:
    #            3
    #          /   \
    #         5     1
    #        / \   / \
    #       6   2 0   8
    #          / \
    #         7   4
    root = build_tree([3, 5, 1, 6, 2, 0, 8, None, None, 7, 4])

    # Находим узлы для тестов
    node_5 = find_node(root, 5)
    node_1 = find_node(root, 1)
    node_4 = find_node(root, 4)
    node_6 = find_node(root, 6)

    # Тест 1: LCA(5, 1) = 3
    lca = lowest_common_ancestor(root, node_5, node_1)
    assert lca.val == 3, "Test 1 failed"

    # Тест 2: LCA(5, 4) = 5 (5 является предком 4)
    lca = lowest_common_ancestor(root, node_5, node_4)
    assert lca.val == 5, "Test 2 failed"

    # Тест 3: LCA(6, 4) = 5
    lca = lowest_common_ancestor(root, node_6, node_4)
    assert lca.val == 5, "Test 3 failed"

    # Тест с путями
    lca_paths = lowest_common_ancestor_with_paths(root, node_5, node_1)
    assert lca_paths.val == 3, "Test paths failed"

    # Тест BST LCA
    #        6
    #       / \
    #      2   8
    #     / \ / \
    #    0  4 7  9
    #      / \
    #     3   5
    bst_root = build_tree([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5])
    bst_2 = find_node(bst_root, 2)
    bst_8 = find_node(bst_root, 8)
    bst_4 = find_node(bst_root, 4)

    lca_bst = lowest_common_ancestor_bst(bst_root, bst_2, bst_8)
    assert lca_bst.val == 6, "BST LCA test 1 failed"

    lca_bst = lowest_common_ancestor_bst(bst_root, bst_2, bst_4)
    assert lca_bst.val == 2, "BST LCA test 2 failed"

    # Тест validate BST
    assert validate_bst(bst_root) == True, "Validate BST test 1 failed"

    invalid_bst = TreeNode(5)
    invalid_bst.left = TreeNode(1)
    invalid_bst.right = TreeNode(6)
    invalid_bst.right.left = TreeNode(3)  # Невалидно: 3 < 5, но справа
    invalid_bst.right.right = TreeNode(7)
    assert validate_bst(invalid_bst) == False, "Validate BST test 2 failed"

    # Тест kth smallest
    assert kth_smallest_bst(bst_root, 1) == 0, "Kth smallest test 1 failed"
    assert kth_smallest_bst(bst_root, 3) == 3, "Kth smallest test 2 failed"

    # Тест distance
    dist = find_distance(root, node_6, node_4)
    assert dist == 3, f"Distance test failed: expected 3, got {dist}"

    print("Все тесты пройдены!")

    # Демонстрация
    print("\n--- Демонстрация ---")
    print("Дерево:")
    print("           3")
    print("         /   \\")
    print("        5     1")
    print("       / \\   / \\")
    print("      6   2 0   8")
    print("         / \\")
    print("        7   4")
    print()
    print(f"LCA(5, 1) = {lowest_common_ancestor(root, node_5, node_1).val}")
    print(f"LCA(5, 4) = {lowest_common_ancestor(root, node_5, node_4).val}")
    print(f"LCA(6, 4) = {lowest_common_ancestor(root, node_6, node_4).val}")
    print(f"Distance(6, 4) = {find_distance(root, node_6, node_4)} рёбер")
