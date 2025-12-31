# Merge Two Sorted Lists
# https://leetcode.com/problems/merge-two-sorted-lists/
# Частота на интервью: ★★★ (очень часто — базовая операция, must know)
#
# Задача: Даны два отсортированных связных списка.
# Слить их в один отсортированный список.
#
# Пример:
#   Input:  list1: 1 -> 2 -> 4
#           list2: 1 -> 3 -> 4
#   Output: 1 -> 1 -> 2 -> 3 -> 4 -> 4
#
# ============================================================================
# КЛЮЧЕВАЯ ИДЕЯ: Техника Dummy Node + Two Pointers
# ============================================================================
# Используем "фиктивный" узел (dummy) в начале результирующего списка.
# Это избавляет от необходимости обрабатывать edge case пустого результата.
#
# Алгоритм (похож на merge в Merge Sort):
# 1. Создаём dummy node
# 2. Сравниваем текущие элементы обоих списков
# 3. Меньший добавляем к результату, сдвигаем указатель
# 4. Когда один список закончился — присоединяем остаток другого
#
# ПОЧЕМУ ЭТО РАБОТАЕТ:
# - Оба списка уже отсортированы
# - На каждом шаге берём минимальный из двух текущих элементов
# - Это гарантирует сортировку результата
#
# СЛОЖНОСТЬ:
# - Время: O(n + m) — каждый узел посещается один раз
# - Память: O(1) — не создаём новых узлов, только переставляем указатели


class ListNode:
    """Узел односвязного списка."""
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def merge_two_lists(list1: ListNode, list2: ListNode) -> ListNode:
    """
    Сливает два отсортированных списка в один.

    Алгоритм: Dummy Node + Two Pointers (итеративный)
    - dummy: фиктивный узел в начале результата
    - curr: указатель на конец результирующего списка
    - Сравниваем элементы, добавляем меньший

    Returns:
        Голова слитого отсортированного списка
    """
    # Dummy node — хитрость, чтобы не обрабатывать пустой результат отдельно
    # dummy.next будет указывать на реальное начало результата
    dummy = ListNode(-1)
    curr = dummy  # curr — "хвост" результирующего списка

    # Пока оба списка не пусты
    while list1 and list2:
        if list1.val <= list2.val:
            # Берём узел из первого списка
            curr.next = list1
            list1 = list1.next
        else:
            # Берём узел из второго списка
            curr.next = list2
            list2 = list2.next

        # Сдвигаем хвост результата
        curr = curr.next

    # Один из списков закончился — присоединяем остаток другого
    # (не нужно копировать по одному, просто указываем на остаток)
    curr.next = list1 if list1 else list2

    # dummy.next — реальное начало результата
    return dummy.next


# ============================================================================
# РЕКУРСИВНЫЙ ПОДХОД
# ============================================================================

def merge_two_lists_recursive(list1: ListNode, list2: ListNode) -> ListNode:
    """
    Сливает списки рекурсивно.

    Время: O(n + m)
    Память: O(n + m) — глубина рекурсии

    Идея:
    - Если один из списков пуст — возвращаем другой
    - Иначе выбираем меньшую голову и рекурсивно сливаем её хвост с другим списком

    Элегантно, но менее эффективно по памяти из-за стека вызовов.
    """
    # База рекурсии: один из списков пуст
    if not list1:
        return list2
    if not list2:
        return list1

    # Рекурсивный случай: выбираем меньшую голову
    if list1.val <= list2.val:
        # list1 станет головой, её хвост — результат слияния остатков
        list1.next = merge_two_lists_recursive(list1.next, list2)
        return list1
    else:
        list2.next = merge_two_lists_recursive(list1, list2.next)
        return list2


# ============================================================================
# ВАРИАЦИИ ЗАДАЧИ (часто спрашивают на интервью):
# ============================================================================

def merge_k_lists(lists: list[ListNode]) -> ListNode:
    """
    Merge k Sorted Lists (LeetCode 23) — Hard, очень важная!
    Частота: ★★★

    Слить k отсортированных списков в один.

    Подход 1: Divide and Conquer (оптимальный)
    Время: O(N log k), где N — общее число узлов, k — число списков
    Память: O(log k) — глубина рекурсии

    Идея:
    - Разбиваем списки пополам
    - Рекурсивно сливаем каждую половину
    - Сливаем две результирующие половины
    """
    if not lists:
        return None
    if len(lists) == 1:
        return lists[0]

    # Divide: разбиваем пополам
    mid = len(lists) // 2
    left = merge_k_lists(lists[:mid])
    right = merge_k_lists(lists[mid:])

    # Conquer: сливаем две половины
    return merge_two_lists(left, right)


def merge_k_lists_heap(lists: list[ListNode]) -> ListNode:
    """
    Merge k Sorted Lists с помощью Min-Heap.
    Частота: ★★★

    Время: O(N log k)
    Память: O(k) — размер кучи

    Идея:
    - Поддерживаем кучу из k элементов (по одному от каждого списка)
    - Извлекаем минимум, добавляем следующий элемент из того же списка
    """
    import heapq

    # Куча будет хранить кортежи (значение, индекс списка, узел)
    # Индекс нужен для сравнения при одинаковых значениях (Python требует)
    heap = []

    # Инициализация: добавляем головы всех списков
    for i, lst in enumerate(lists):
        if lst:
            heapq.heappush(heap, (lst.val, i, lst))

    dummy = ListNode(-1)
    curr = dummy

    while heap:
        val, i, node = heapq.heappop(heap)

        # Добавляем минимальный узел к результату
        curr.next = node
        curr = curr.next

        # Если в этом списке есть ещё элементы — добавляем следующий
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))

    return dummy.next


def sort_list(head: ListNode) -> ListNode:
    """
    Sort List (LeetCode 148) — сортировка связного списка.
    Частота: ★★★

    Отсортировать связный список за O(n log n) времени и O(1) памяти.

    Время: O(n log n)
    Память: O(log n) для рекурсии, O(1) для итеративной версии

    Алгоритм: Merge Sort для связного списка
    1. Найти середину (fast/slow pointers)
    2. Разделить список на две половины
    3. Рекурсивно отсортировать каждую половину
    4. Слить отсортированные половины
    """
    # База: пустой список или один элемент
    if not head or not head.next:
        return head

    # 1. Находим середину списка (slow остановится на середине)
    slow, fast = head, head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    # 2. Разделяем список на две половины
    mid = slow.next
    slow.next = None  # Разрываем связь

    # 3. Рекурсивно сортируем
    left = sort_list(head)
    right = sort_list(mid)

    # 4. Сливаем
    return merge_two_lists(left, right)


def add_two_numbers(l1: ListNode, l2: ListNode) -> ListNode:
    """
    Add Two Numbers (LeetCode 2)
    Частота: ★★★

    Два числа представлены связными списками (цифры в обратном порядке).
    Вернуть их сумму в том же формате.

    Пример:
        l1: 2 -> 4 -> 3  (число 342)
        l2: 5 -> 6 -> 4  (число 465)
        Output: 7 -> 0 -> 8  (число 807, т.к. 342 + 465 = 807)

    Время: O(max(n, m))
    Память: O(max(n, m)) — для результата
    """
    dummy = ListNode(0)
    curr = dummy
    carry = 0  # Перенос

    while l1 or l2 or carry:
        # Берём значения (0 если список закончился)
        val1 = l1.val if l1 else 0
        val2 = l2.val if l2 else 0

        # Вычисляем сумму и новый перенос
        total = val1 + val2 + carry
        carry = total // 10
        digit = total % 10

        # Создаём новый узел
        curr.next = ListNode(digit)
        curr = curr.next

        # Сдвигаем указатели
        if l1:
            l1 = l1.next
        if l2:
            l2 = l2.next

    return dummy.next


def remove_nth_from_end(head: ListNode, n: int) -> ListNode:
    """
    Remove Nth Node From End of List (LeetCode 19)
    Частота: ★★★

    Удалить n-й узел с конца списка.

    Пример:
        Input:  1 -> 2 -> 3 -> 4 -> 5, n = 2
        Output: 1 -> 2 -> 3 -> 5

    Время: O(L) — один проход!
    Память: O(1)

    Идея: Two Pointers с разрывом в n шагов
    - fast уходит на n шагов вперёд
    - Потом оба двигаются синхронно
    - Когда fast достигнет конца, slow будет перед удаляемым узлом
    """
    dummy = ListNode(0, head)
    fast = slow = dummy

    # fast уходит на n+1 шагов вперёд (чтобы slow был ПЕРЕД удаляемым)
    for _ in range(n + 1):
        fast = fast.next

    # Двигаемся синхронно до конца
    while fast:
        fast = fast.next
        slow = slow.next

    # Удаляем узел: slow.next -> slow.next.next
    slow.next = slow.next.next

    return dummy.next


def odd_even_list(head: ListNode) -> ListNode:
    """
    Odd Even Linked List (LeetCode 328)
    Частота: ★★☆

    Перегруппировать список: сначала все узлы на нечётных позициях,
    затем все на чётных (позиции 1-indexed).

    Пример:
        Input:  1 -> 2 -> 3 -> 4 -> 5
        Output: 1 -> 3 -> 5 -> 2 -> 4

    Время: O(n)
    Память: O(1)
    """
    if not head or not head.next:
        return head

    odd = head           # Голова нечётных
    even = head.next     # Голова чётных
    even_head = even     # Сохраняем для соединения в конце

    while even and even.next:
        odd.next = even.next   # odd -> следующий нечётный
        odd = odd.next
        even.next = odd.next   # even -> следующий чётный
        even = even.next

    # Соединяем: нечётные -> чётные
    odd.next = even_head

    return head


def reorder_list(head: ListNode) -> None:
    """
    Reorder List (LeetCode 143)
    Частота: ★★★

    Переупорядочить список: L0 → Ln → L1 → Ln-1 → L2 → Ln-2 → ...

    Пример:
        Input:  1 -> 2 -> 3 -> 4 -> 5
        Output: 1 -> 5 -> 2 -> 4 -> 3

    Время: O(n)
    Память: O(1)

    Алгоритм (комбинация трёх паттернов!):
    1. Найти середину (fast/slow)
    2. Развернуть вторую половину
    3. Слить две половины поочерёдно
    """
    if not head or not head.next:
        return

    # 1. Находим середину
    slow, fast = head, head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next

    # 2. Разворачиваем вторую половину
    second = slow.next
    slow.next = None  # Разрываем список

    prev = None
    while second:
        next_node = second.next
        second.next = prev
        prev = second
        second = next_node
    second = prev  # Теперь second — голова развёрнутой второй половины

    # 3. Сливаем поочерёдно
    first = head
    while second:
        tmp1, tmp2 = first.next, second.next
        first.next = second
        second.next = tmp1
        first, second = tmp1, tmp2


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


def linked_to_list(head: ListNode) -> list:
    """Преобразует связный список в массив."""
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result


# Tests
if __name__ == "__main__":
    # Тест 1: базовое слияние
    list1 = list_to_linked([1, 2, 4])
    list2 = list_to_linked([1, 3, 4])
    merged = merge_two_lists(list1, list2)
    assert linked_to_list(merged) == [1, 1, 2, 3, 4, 4], "Test 1 failed"

    # Тест 2: один список пустой
    list1 = list_to_linked([])
    list2 = list_to_linked([0])
    merged = merge_two_lists(list1, list2)
    assert linked_to_list(merged) == [0], "Test 2 failed"

    # Тест 3: оба списка пустые
    merged = merge_two_lists(None, None)
    assert merged is None, "Test 3 failed"

    # Тест 4: рекурсивный подход
    list1 = list_to_linked([1, 2, 4])
    list2 = list_to_linked([1, 3, 4])
    merged = merge_two_lists_recursive(list1, list2)
    assert linked_to_list(merged) == [1, 1, 2, 3, 4, 4], "Recursive test failed"

    # Тест 5: merge k lists
    lists = [
        list_to_linked([1, 4, 5]),
        list_to_linked([1, 3, 4]),
        list_to_linked([2, 6])
    ]
    merged = merge_k_lists(lists)
    assert linked_to_list(merged) == [1, 1, 2, 3, 4, 4, 5, 6], "Merge k lists test failed"

    # Тест 6: sort list
    head = list_to_linked([4, 2, 1, 3])
    sorted_head = sort_list(head)
    assert linked_to_list(sorted_head) == [1, 2, 3, 4], "Sort list test failed"

    # Тест 7: add two numbers
    l1 = list_to_linked([2, 4, 3])  # 342
    l2 = list_to_linked([5, 6, 4])  # 465
    result = add_two_numbers(l1, l2)
    assert linked_to_list(result) == [7, 0, 8], "Add two numbers test failed"  # 807

    # Тест 8: remove nth from end
    head = list_to_linked([1, 2, 3, 4, 5])
    result = remove_nth_from_end(head, 2)
    assert linked_to_list(result) == [1, 2, 3, 5], "Remove nth test failed"

    # Тест 9: odd even list
    head = list_to_linked([1, 2, 3, 4, 5])
    result = odd_even_list(head)
    assert linked_to_list(result) == [1, 3, 5, 2, 4], "Odd even test failed"

    # Тест 10: reorder list
    head = list_to_linked([1, 2, 3, 4, 5])
    reorder_list(head)
    assert linked_to_list(head) == [1, 5, 2, 4, 3], "Reorder test failed"

    print("Все тесты пройдены!")

    # Демонстрация
    print("\n--- Демонстрация ---")
    list1 = list_to_linked([1, 2, 4])
    list2 = list_to_linked([1, 3, 4])
    print(f"list1: {linked_to_list(list1)}")
    print(f"list2: {linked_to_list(list2)}")
    merged = merge_two_lists(list1, list2)
    print(f"merged: {linked_to_list(merged)}")

    print("\n--- Важные паттерны Linked List ---")
    print("1. Dummy Node — избегаем edge cases с пустым результатом")
    print("2. Two Pointers — поиск середины, n-й с конца")
    print("3. Fast/Slow — обнаружение цикла, середина")
    print("4. Разворот списка — базовый building block")
    print("5. Merge — слияние отсортированных списков")
