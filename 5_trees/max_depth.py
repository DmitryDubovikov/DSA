# Maximum Depth of Binary Tree
# https://leetcode.com/problems/maximum-depth-of-binary-tree/
# Частота на интервью: ★★★ (очень часто — классическая задача для разминки)
#
# Задача: Найти максимальную глубину бинарного дерева.
# Глубина = количество узлов на самом длинном пути от корня до листа.
#
# Пример:
#        3
#       / \
#      9  20
#        /  \
#       15   7
#
# Ответ: 3 (путь 3 → 20 → 15 или 3 → 20 → 7)
#
# ============================================================================
# КЛЮЧЕВАЯ ИДЕЯ
# ============================================================================
# Глубина дерева = 1 + max(глубина левого поддерева, глубина правого поддерева)
#
# Это классическая рекурсивная задача:
# - База: пустое дерево имеет глубину 0
# - Рекурсия: глубина = 1 (текущий узел) + максимум из глубин поддеревьев
#
# Альтернативно можно решить через BFS (подсчёт уровней).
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
# РЕШЕНИЕ 1: РЕКУРСИВНЫЙ DFS (оптимальное и каноническое)
# ============================================================================

def max_depth(root: Optional[TreeNode]) -> int:
    """
    Находит максимальную глубину дерева рекурсивно.

    Алгоритм (DFS):
    1. Если дерево пустое — глубина 0
    2. Иначе: 1 + max(глубина_левого, глубина_правого)

    Время: O(n) — посещаем каждый узел ровно один раз
    Память: O(h) — глубина стека рекурсии, где h = высота дерева
            - Худший случай (скошенное дерево): O(n)
            - Лучший случай (сбалансированное): O(log n)

    Это САМОЕ элегантное решение и ожидается на интервью!
    """
    # База рекурсии: пустое дерево
    if not root:
        return 0

    # Рекурсивно находим глубину поддеревьев
    left_depth = max_depth(root.left)
    right_depth = max_depth(root.right)

    # Глубина = 1 (этот узел) + максимум из поддеревьев
    return 1 + max(left_depth, right_depth)


# ============================================================================
# РЕШЕНИЕ 2: ИТЕРАТИВНЫЙ BFS (подсчёт уровней)
# ============================================================================

def max_depth_bfs(root: Optional[TreeNode]) -> int:
    """
    Находит максимальную глубину через BFS (обход по уровням).

    Идея: Количество уровней = глубина дерева.
    Просто считаем, сколько раз мы обработали очередной уровень.

    Время: O(n)
    Память: O(w) — максимальная ширина дерева (может быть до n/2)

    Полезно знать как альтернативу рекурсии!
    """
    if not root:
        return 0

    depth = 0
    queue = deque([root])

    while queue:
        depth += 1  # Начинаем новый уровень

        # Обрабатываем все узлы текущего уровня
        level_size = len(queue)
        for _ in range(level_size):
            node = queue.popleft()
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

    return depth


# ============================================================================
# РЕШЕНИЕ 3: ИТЕРАТИВНЫЙ DFS со стеком
# ============================================================================

def max_depth_iterative_dfs(root: Optional[TreeNode]) -> int:
    """
    Итеративный DFS с использованием стека.

    Храним пары (узел, глубина) в стеке.
    Отслеживаем максимальную глубину среди листьев.

    Время: O(n)
    Память: O(h)

    Показывает понимание связи рекурсии и стека.
    """
    if not root:
        return 0

    max_d = 0
    stack = [(root, 1)]  # (узел, текущая глубина)

    while stack:
        node, depth = stack.pop()
        max_d = max(max_d, depth)

        # Добавляем детей с увеличенной глубиной
        if node.left:
            stack.append((node.left, depth + 1))
        if node.right:
            stack.append((node.right, depth + 1))

    return max_d


# ============================================================================
# СВЯЗАННЫЕ ЗАДАЧИ (важно для интервью!)
# ============================================================================

def min_depth(root: Optional[TreeNode]) -> int:
    """
    Minimum Depth of Binary Tree (LeetCode 111)
    Частота: ★★☆

    Найти минимальную глубину — путь до ближайшего ЛИСТА.

    ВАЖНО: Лист — это узел БЕЗ детей! Если у узла есть один ребёнок,
    мы НЕ считаем этот узел конечной точкой.

    Пример:
        2
         \
          3
           \
            4

    min_depth = 3, НЕ 1! (узел 2 — не лист, у него есть ребёнок)

    Лучшее решение — BFS, так как находит ближайший лист первым.

    Время: O(n) в худшем случае
    Память: O(w)
    """
    if not root:
        return 0

    queue = deque([(root, 1)])

    while queue:
        node, depth = queue.popleft()

        # Нашли лист — это минимальная глубина!
        if not node.left and not node.right:
            return depth

        # Добавляем детей
        if node.left:
            queue.append((node.left, depth + 1))
        if node.right:
            queue.append((node.right, depth + 1))

    return 0  # Не должны сюда дойти


def is_balanced(root: Optional[TreeNode]) -> bool:
    """
    Balanced Binary Tree (LeetCode 110)
    Частота: ★★★

    Проверить, является ли дерево сбалансированным.
    Сбалансированное = для КАЖДОГО узла разница глубин поддеревьев <= 1.

    Наивный подход O(n²): для каждого узла вызвать max_depth.
    Оптимальный подход O(n): за один DFS проверяем и высоту, и баланс.

    Идея: Возвращаем -1 если поддерево несбалансировано,
          иначе возвращаем высоту.

    Время: O(n) — каждый узел посещается один раз
    Память: O(h)
    """
    def check_height(node: Optional[TreeNode]) -> int:
        """
        Возвращает высоту поддерева, или -1 если несбалансировано.
        """
        if not node:
            return 0

        # Проверяем левое поддерево
        left_height = check_height(node.left)
        if left_height == -1:  # Левое уже несбалансировано
            return -1

        # Проверяем правое поддерево
        right_height = check_height(node.right)
        if right_height == -1:  # Правое уже несбалансировано
            return -1

        # Проверяем баланс текущего узла
        if abs(left_height - right_height) > 1:
            return -1

        # Всё ок — возвращаем высоту
        return 1 + max(left_height, right_height)

    return check_height(root) != -1


def diameter_of_binary_tree(root: Optional[TreeNode]) -> int:
    """
    Diameter of Binary Tree (LeetCode 543)
    Частота: ★★★

    Диаметр = самый длинный путь между любыми двумя узлами.
    Путь измеряется в РЁБРАХ (не узлах).

    Ключевое наблюдение: Самый длинный путь через узел =
    = глубина_левого + глубина_правого

    НО! Этот путь может НЕ проходить через корень.
    Поэтому нужно проверить каждый узел.

    Пример:
           1
          / \
         2   3
        / \
       4   5

    Диаметр = 3 (путь 4 → 2 → 1 → 3 или 5 → 2 → 1 → 3)

    Время: O(n)
    Память: O(h)
    """
    diameter = 0

    def depth(node: Optional[TreeNode]) -> int:
        nonlocal diameter

        if not node:
            return 0

        left_depth = depth(node.left)
        right_depth = depth(node.right)

        # Обновляем диаметр: путь через текущий узел
        diameter = max(diameter, left_depth + right_depth)

        # Возвращаем глубину для родителя
        return 1 + max(left_depth, right_depth)

    depth(root)
    return diameter


def is_same_tree(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
    """
    Same Tree (LeetCode 100)
    Частота: ★★☆

    Проверить, идентичны ли два дерева.

    Время: O(min(n, m))
    Память: O(min(h1, h2))
    """
    # Оба пустые — идентичны
    if not p and not q:
        return True

    # Только одно пустое — не идентичны
    if not p or not q:
        return False

    # Сравниваем значения и рекурсивно поддеревья
    return (p.val == q.val and
            is_same_tree(p.left, q.left) and
            is_same_tree(p.right, q.right))


def is_subtree(root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
    """
    Subtree of Another Tree (LeetCode 572)
    Частота: ★★★

    Проверить, является ли subRoot поддеревом root.

    Время: O(n * m) в худшем случае
    Память: O(n)
    """
    if not subRoot:
        return True
    if not root:
        return False

    # Проверяем: или текущее поддерево идентично,
    # или ищем в левом/правом поддереве
    return (is_same_tree(root, subRoot) or
            is_subtree(root.left, subRoot) or
            is_subtree(root.right, subRoot))


def invert_tree(root: Optional[TreeNode]) -> Optional[TreeNode]:
    """
    Invert Binary Tree (LeetCode 226)
    Частота: ★★★

    Инвертировать (отзеркалить) дерево.

    Пример:
         4              4
        / \            / \
       2   7    →     7   2
      / \ / \        / \ / \
     1  3 6  9      9  6 3  1

    Время: O(n)
    Память: O(h)
    """
    if not root:
        return None

    # Меняем местами детей
    root.left, root.right = root.right, root.left

    # Рекурсивно инвертируем поддеревья
    invert_tree(root.left)
    invert_tree(root.right)

    return root


def is_symmetric(root: Optional[TreeNode]) -> bool:
    """
    Symmetric Tree (LeetCode 101)
    Частота: ★★★

    Проверить, симметрично ли дерево относительно центра.

    Пример симметричного дерева:
           1
          / \
         2   2
        / \ / \
       3  4 4  3

    Время: O(n)
    Память: O(h)
    """
    def is_mirror(left: Optional[TreeNode], right: Optional[TreeNode]) -> bool:
        # Оба пустые — симметричны
        if not left and not right:
            return True

        # Только один пустой — не симметричны
        if not left or not right:
            return False

        # Значения равны И "внешние" поддеревья симметричны И "внутренние" симметричны
        return (left.val == right.val and
                is_mirror(left.left, right.right) and
                is_mirror(left.right, right.left))

    if not root:
        return True

    return is_mirror(root.left, root.right)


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


# Tests
if __name__ == "__main__":
    # Тест 1: основной пример
    #        3
    #       / \
    #      9  20
    #        /  \
    #       15   7
    root = build_tree([3, 9, 20, None, None, 15, 7])
    assert max_depth(root) == 3, "Test 1 failed"
    assert max_depth_bfs(root) == 3, "Test 1 BFS failed"
    assert max_depth_iterative_dfs(root) == 3, "Test 1 iterative DFS failed"

    # Тест 2: пустое дерево
    assert max_depth(None) == 0, "Test 2 failed"

    # Тест 3: один узел
    single = TreeNode(1)
    assert max_depth(single) == 1, "Test 3 failed"

    # Тест 4: скошенное дерево
    #   1
    #    \
    #     2
    #      \
    #       3
    skewed = build_tree([1, None, 2, None, None, None, 3])
    # Перестроим вручную для правильной структуры
    skewed = TreeNode(1)
    skewed.right = TreeNode(2)
    skewed.right.right = TreeNode(3)
    assert max_depth(skewed) == 3, "Test 4 failed"

    # Тесты связанных задач
    # min_depth
    root_min = build_tree([2, None, 3, None, None, None, 4])
    root_min = TreeNode(2)
    root_min.right = TreeNode(3)
    root_min.right.right = TreeNode(4)
    assert min_depth(root_min) == 3, "Min depth test failed"

    # is_balanced
    balanced = build_tree([3, 9, 20, None, None, 15, 7])
    assert is_balanced(balanced) == True, "Balanced test 1 failed"

    unbalanced = TreeNode(1)
    unbalanced.left = TreeNode(2)
    unbalanced.left.left = TreeNode(3)
    assert is_balanced(unbalanced) == False, "Balanced test 2 failed"

    # diameter
    diameter_tree = build_tree([1, 2, 3, 4, 5])
    assert diameter_of_binary_tree(diameter_tree) == 3, "Diameter test failed"

    # is_symmetric
    symmetric = build_tree([1, 2, 2, 3, 4, 4, 3])
    assert is_symmetric(symmetric) == True, "Symmetric test failed"

    not_symmetric = build_tree([1, 2, 2, None, 3, None, 3])
    assert is_symmetric(not_symmetric) == False, "Not symmetric test failed"

    print("Все тесты пройдены!")

    # Демонстрация
    print("\n--- Демонстрация ---")
    print("Дерево:")
    print("       3")
    print("      / \\")
    print("     9  20")
    print("       /  \\")
    print("      15   7")
    root = build_tree([3, 9, 20, None, None, 15, 7])
    print(f"\nМаксимальная глубина: {max_depth(root)}")
    print(f"Сбалансировано: {is_balanced(root)}")
    print(f"Симметрично: {is_symmetric(root)}")
