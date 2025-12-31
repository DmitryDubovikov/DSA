# Linked List Cycle
# https://leetcode.com/problems/linked-list-cycle/
# Частота на интервью: ★★★ (очень часто — классика, must know)
#
# Задача: Определить, есть ли цикл в односвязном списке.
# Цикл существует, если какой-то узел можно достичь повторно,
# следуя по указателям next.
#
# Пример:
#   3 -> 2 -> 0 -> -4
#        ↑_________↓   (цикл: -4 указывает на 2)
#   Output: True
#
#   1 -> 2 -> None
#   Output: False
#
# ============================================================================
# КЛЮЧЕВАЯ ИДЕЯ: Алгоритм Флойда (Floyd's Cycle Detection)
# ============================================================================
# Также известен как "Черепаха и заяц" (Tortoise and Hare).
#
# Идея:
# - Два указателя: slow (черепаха) двигается на 1 шаг, fast (заяц) — на 2 шага
# - Если цикла нет: fast дойдёт до конца (None)
# - Если цикл есть: fast и slow обязательно встретятся внутри цикла
#
# ПОЧЕМУ ЭТО РАБОТАЕТ:
# - Представьте круговую беговую дорожку
# - Заяц бежит в 2 раза быстрее черепахи
# - На каждой итерации расстояние между ними уменьшается на 1
# - Рано или поздно заяц "догонит" черепаху
#
# Математически: если длина цикла = L, то fast догонит slow максимум за L шагов
# после входа slow в цикл.
#
# СЛОЖНОСТЬ:
# - Время: O(n) — в худшем случае пройдём список дважды
# - Память: O(1) — только два указателя!


class ListNode:
    """Узел односвязного списка."""
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def has_cycle(head: ListNode) -> bool:
    """
    Определяет наличие цикла в списке (алгоритм Флойда).

    Алгоритм: Fast & Slow Pointers (Two Pointers)
    - slow двигается на 1 шаг за итерацию
    - fast двигается на 2 шага за итерацию
    - Если встретятся — цикл есть
    - Если fast достигнет None — цикла нет

    Returns:
        True если цикл есть, False если нет
    """
    # Edge case: пустой список или один элемент без цикла
    if not head or not head.next:
        return False

    # Инициализация: можно оба с head, но тогда нужен do-while
    # Проще: slow = head, fast = head.next (тогда while slow != fast работает)
    slow = head
    fast = head

    # Проверяем fast и fast.next, потому что fast двигается на 2 шага
    while fast and fast.next:
        slow = slow.next        # Черепаха: 1 шаг
        fast = fast.next.next   # Заяц: 2 шага

        # Если встретились — цикл найден!
        if slow == fast:
            return True

    # fast достиг конца списка — цикла нет
    return False


# ============================================================================
# АЛЬТЕРНАТИВНЫЙ ПОДХОД: HashSet
# ============================================================================

def has_cycle_hashset(head: ListNode) -> bool:
    """
    Определяет наличие цикла с помощью HashSet.

    Идея: запоминаем все посещённые узлы.
    Если встретили узел повторно — цикл есть.

    Время: O(n)
    Память: O(n) — храним до n узлов

    Когда использовать:
    - Проще для понимания
    - Подходит для отладки
    - На интервью показать как "наивный" подход перед оптимальным
    """
    seen = set()
    current = head

    while current:
        # Проверяем по id объекта, а не по значению!
        # (в списке могут быть одинаковые значения)
        if id(current) in seen:
            return True
        seen.add(id(current))
        current = current.next

    return False


# ============================================================================
# ВАРИАЦИИ ЗАДАЧИ (часто спрашивают как follow-up):
# ============================================================================

def detect_cycle(head: ListNode) -> ListNode:
    """
    Linked List Cycle II (LeetCode 142) — найти НАЧАЛО цикла.
    Частота: ★★★

    Возвращает узел, где начинается цикл, или None если цикла нет.

    Время: O(n)
    Память: O(1)

    КЛЮЧЕВАЯ ИДЕЯ (математическое доказательство):

    Обозначения:
    - F = расстояние от head до начала цикла
    - C = длина цикла
    - a = расстояние от начала цикла до точки встречи

    Когда slow и fast встретились:
    - slow прошёл: F + a
    - fast прошёл: F + a + k*C (где k — количество полных кругов)

    Так как fast движется в 2 раза быстрее:
    2(F + a) = F + a + k*C
    F + a = k*C
    F = k*C - a

    Это значит: расстояние от head до начала цикла (F)
    равно расстоянию от точки встречи до начала цикла (kC - a)!

    Алгоритм:
    1. Найти точку встречи (как в has_cycle)
    2. Один указатель — с head, другой — с точки встречи
    3. Оба двигаются по 1 шагу — встретятся в начале цикла
    """
    if not head or not head.next:
        return None

    # Фаза 1: Найти точку встречи
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            break
    else:
        # Цикла нет (fast достиг конца)
        return None

    # Фаза 2: Найти начало цикла
    # Один указатель с head, другой с точки встречи
    slow = head
    while slow != fast:
        slow = slow.next
        fast = fast.next

    # Точка встречи — начало цикла
    return slow


def cycle_length(head: ListNode) -> int:
    """
    Найти длину цикла в списке.
    Частота: ★★☆

    Возвращает длину цикла или 0 если цикла нет.

    Время: O(n)
    Память: O(1)

    Идея:
    1. Найти точку встречи (алгоритм Флойда)
    2. От точки встречи пройти по циклу, считая шаги,
       пока не вернёмся в ту же точку
    """
    if not head or not head.next:
        return 0

    # Фаза 1: Найти точку встречи
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            # Фаза 2: Подсчитать длину цикла
            length = 1
            current = slow.next
            while current != slow:
                length += 1
                current = current.next
            return length

    return 0  # Цикла нет


def find_duplicate(nums: list[int]) -> int:
    """
    Find the Duplicate Number (LeetCode 287)
    Частота: ★★★

    В массиве из n+1 чисел (от 1 до n) найти дубликат.
    Гарантируется, что дубликат ровно один.

    Ограничения:
    - Нельзя модифицировать массив
    - Нужен O(1) памяти

    Время: O(n)
    Память: O(1)

    ГЕНИАЛЬНАЯ ИДЕЯ:
    Представляем массив как связный список!
    - Индекс = узел
    - nums[i] = next указатель

    Пример: [1, 3, 4, 2, 2]
    - 0 → 1 → 3 → 2 → 4 → 2 (цикл!)
            ↑_______↓

    Дубликат = начало цикла (на него указывают 2+ "узла")
    """
    # Фаза 1: Найти точку встречи
    slow = fast = 0
    while True:
        slow = nums[slow]       # Один шаг
        fast = nums[nums[fast]] # Два шага
        if slow == fast:
            break

    # Фаза 2: Найти начало цикла (дубликат)
    slow = 0
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]

    return slow


def get_intersection_node(headA: ListNode, headB: ListNode) -> ListNode:
    """
    Intersection of Two Linked Lists (LeetCode 160)
    Частота: ★★★

    Найти узел пересечения двух списков (Y-образная структура).

    Пример:
        A: 4 -> 1 ↘
                   8 -> 4 -> 5
        B: 5 -> 6 -> 1 ↗

    Output: узел со значением 8

    Время: O(n + m)
    Память: O(1)

    ЭЛЕГАНТНАЯ ИДЕЯ:
    - Указатель A проходит: listA → listB
    - Указатель B проходит: listB → listA
    - Оба пройдут одинаковое расстояние: (lenA + lenB)
    - Если есть пересечение — встретятся в нём
    - Если нет — оба станут None одновременно

    Почему работает:
    - lenA = a + c (где c — общая часть)
    - lenB = b + c
    - A пройдёт: a + c + b
    - B пройдёт: b + c + a
    - a + c + b = b + c + a → встретятся!
    """
    if not headA or not headB:
        return None

    pA, pB = headA, headB

    # Когда указатель доходит до конца, переключаем на другой список
    while pA != pB:
        pA = pA.next if pA else headB
        pB = pB.next if pB else headA

    return pA  # Либо точка пересечения, либо None


# ============================================================================
# ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ ДЛЯ ТЕСТИРОВАНИЯ
# ============================================================================

def list_to_linked(arr: list) -> ListNode:
    """Создаёт связный список из массива."""
    if not arr:
        return None
    head = ListNode(arr[0])
    curr = head
    for val in arr[1:]:
        curr.next = ListNode(val)
        curr = curr.next
    return head


def create_cycle(head: ListNode, pos: int) -> ListNode:
    """
    Создаёт цикл: последний узел указывает на узел с индексом pos.
    pos = -1 означает отсутствие цикла.
    """
    if not head or pos < 0:
        return head

    # Находим узел на позиции pos
    cycle_start = head
    for _ in range(pos):
        cycle_start = cycle_start.next

    # Находим последний узел
    tail = head
    while tail.next:
        tail = tail.next

    # Создаём цикл
    tail.next = cycle_start
    return head


# Tests
if __name__ == "__main__":
    # Тест 1: список с циклом
    head = list_to_linked([3, 2, 0, -4])
    create_cycle(head, 1)  # -4 указывает на 2
    assert has_cycle(head) == True, "Test 1 failed"

    # Тест 2: список без цикла
    head = list_to_linked([1, 2, 3])
    assert has_cycle(head) == False, "Test 2 failed"

    # Тест 3: пустой список
    assert has_cycle(None) == False, "Test 3 failed"

    # Тест 4: один элемент без цикла
    head = list_to_linked([1])
    assert has_cycle(head) == False, "Test 4 failed"

    # Тест 5: один элемент с циклом на себя
    head = list_to_linked([1])
    head.next = head
    assert has_cycle(head) == True, "Test 5 failed"

    # Тест 6: HashSet подход
    head = list_to_linked([3, 2, 0, -4])
    create_cycle(head, 1)
    assert has_cycle_hashset(head) == True, "HashSet test failed"

    # Тест 7: detect_cycle (найти начало цикла)
    head = list_to_linked([3, 2, 0, -4])
    cycle_node = head.next  # Узел со значением 2
    create_cycle(head, 1)
    result = detect_cycle(head)
    assert result == cycle_node, "Detect cycle test failed"

    # Тест 8: cycle_length
    head = list_to_linked([3, 2, 0, -4])
    create_cycle(head, 1)
    assert cycle_length(head) == 3, "Cycle length test failed"  # 2 -> 0 -> -4 -> 2

    # Тест 9: find_duplicate
    assert find_duplicate([1, 3, 4, 2, 2]) == 2, "Find duplicate test 1 failed"
    assert find_duplicate([3, 1, 3, 4, 2]) == 3, "Find duplicate test 2 failed"

    # Тест 10: get_intersection_node
    # Создаём пересекающиеся списки: A: 4->1->8->4->5, B: 5->6->1->8->4->5
    common = list_to_linked([8, 4, 5])
    headA = ListNode(4, ListNode(1, common))
    headB = ListNode(5, ListNode(6, ListNode(1, common)))
    assert get_intersection_node(headA, headB) == common, "Intersection test failed"

    # Тест 11: нет пересечения
    headA = list_to_linked([1, 2, 3])
    headB = list_to_linked([4, 5, 6])
    assert get_intersection_node(headA, headB) is None, "No intersection test failed"

    print("Все тесты пройдены!")

    # Демонстрация
    print("\n--- Демонстрация ---")
    print("Алгоритм Флойда (Fast & Slow Pointers):")
    print("  1. slow двигается на 1 шаг")
    print("  2. fast двигается на 2 шага")
    print("  3. Если встретились — цикл есть!")
    print("\nЭтот паттерн используется в:")
    print("  - Linked List Cycle (I, II)")
    print("  - Find the Duplicate Number")
    print("  - Happy Number")
    print("  - Middle of the Linked List")
