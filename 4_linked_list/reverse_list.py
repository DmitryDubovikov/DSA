# Reverse Linked List
# https://leetcode.com/problems/reverse-linked-list/
# Частота на интервью: ★★★ (очень часто — абсолютная классика, must know)
#
# Задача: Дан head односвязного списка. Развернуть список и вернуть новый head.
#
# Пример:
#   Input:  1 -> 2 -> 3 -> 4 -> 5 -> None
#   Output: 5 -> 4 -> 3 -> 2 -> 1 -> None
#
# ============================================================================
# КЛЮЧЕВАЯ ИДЕЯ (итеративный подход):
# ============================================================================
# Проходим по списку и для каждого узла "разворачиваем" указатель next.
# Нужно аккуратно сохранять ссылки, чтобы не потерять хвост списка.
#
# Визуализация одной итерации:
#   prev    curr    next_node
#   None <- [1]  -> [2] -> [3] -> None
#           ↓
#   После: curr.next = prev, затем сдвигаем все указатели вправо
#
# ПОЧЕМУ ЭТО РАБОТАЕТ:
# - Храним три указателя: prev (уже развёрнутая часть), curr (текущий),
#   next_node (чтобы не потерять остаток)
# - На каждом шаге: сохраняем next, разворачиваем указатель, сдвигаем prev и curr
#
# СЛОЖНОСТЬ:
# - Время: O(n) — один проход по списку
# - Память: O(1) — только три указателя, константная память


class ListNode:
    """Узел односвязного списка."""
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverse_list(head: ListNode) -> ListNode:
    """
    Разворачивает односвязный список итеративно.

    Алгоритм: Three Pointers
    - prev: указывает на уже развёрнутую часть (изначально None)
    - curr: текущий узел, который обрабатываем
    - next_node: временно сохраняем следующий узел, чтобы не потерять

    Returns:
        Новый head развёрнутого списка (бывший хвост)
    """
    prev = None  # Развёрнутая часть изначально пуста
    curr = head  # Начинаем с головы

    while curr:
        # 1. Сохраняем следующий узел (иначе потеряем после разворота указателя)
        next_node = curr.next

        # 2. Разворачиваем указатель: теперь curr указывает назад
        curr.next = prev

        # 3. Сдвигаем prev и curr на одну позицию вперёд
        prev = curr
        curr = next_node

    # После цикла curr = None, prev указывает на последний узел
    # (который теперь стал первым)
    return prev


# ============================================================================
# РЕКУРСИВНЫЙ ПОДХОД (важно знать для интервью!)
# ============================================================================

def reverse_list_recursive(head: ListNode) -> ListNode:
    """
    Разворачивает список рекурсивно.

    Время: O(n) — каждый узел посещается один раз
    Память: O(n) — глубина рекурсии равна длине списка (стек вызовов)

    Идея:
    - База: пустой список или один узел — возвращаем как есть
    - Рекурсия: разворачиваем хвост, затем прикрепляем текущий узел в конец

    Визуализация для [1] -> [2] -> [3] -> None:
    1. Рекурсивно доходим до конца: new_head = [3]
    2. Возвращаемся: head=[2], head.next.next = head → [3] -> [2]
    3. Возвращаемся: head=[1], head.next.next = head → [3] -> [2] -> [1]
    """
    # База рекурсии: пустой список или единственный узел
    if not head or not head.next:
        return head

    # Рекурсивно разворачиваем хвост
    # new_head будет указывать на последний узел оригинального списка
    new_head = reverse_list_recursive(head.next)

    # Магия: делаем так, чтобы следующий узел указывал на текущий
    # head.next — это следующий узел, head.next.next — его указатель
    head.next.next = head

    # Обнуляем указатель текущего узла (он станет хвостом)
    head.next = None

    # new_head не меняется — это всегда бывший хвост (новая голова)
    return new_head


# ============================================================================
# ВАРИАЦИИ ЗАДАЧИ (часто спрашивают на интервью):
# ============================================================================

def reverse_between(head: ListNode, left: int, right: int) -> ListNode:
    """
    Reverse Linked List II (LeetCode 92) — развернуть часть списка.
    Частота: ★★☆

    Развернуть узлы с позиции left до позиции right (1-indexed).

    Пример:
        Input:  1 -> 2 -> 3 -> 4 -> 5, left=2, right=4
        Output: 1 -> 4 -> 3 -> 2 -> 5

    Время: O(n)
    Память: O(1)

    Идея:
    1. Дойти до позиции left-1 (это будет "соединитель" слева)
    2. Развернуть подсписок от left до right
    3. Соединить концы
    """
    if not head or left == right:
        return head

    # Dummy node упрощает edge cases (когда left = 1)
    dummy = ListNode(0, head)

    # 1. Находим узел перед позицией left
    prev_left = dummy
    for _ in range(left - 1):
        prev_left = prev_left.next

    # 2. Разворачиваем подсписок
    # prev_left.next — первый узел для разворота (станет последним в подсписке)
    curr = prev_left.next
    prev = None

    for _ in range(right - left + 1):
        next_node = curr.next
        curr.next = prev
        prev = curr
        curr = next_node

    # 3. Соединяем:
    # - prev_left.next (старый первый) теперь должен указывать на curr (остаток)
    # - prev_left должен указывать на prev (новый первый развёрнутой части)
    prev_left.next.next = curr  # Старый первый -> остаток после right
    prev_left.next = prev       # Перед left -> новый первый (бывший right)

    return dummy.next


def reverse_k_group(head: ListNode, k: int) -> ListNode:
    """
    Reverse Nodes in k-Group (LeetCode 25) — Hard, но важная!
    Частота: ★★☆

    Разворачивать список группами по k узлов.
    Если осталось меньше k — не разворачивать.

    Пример:
        Input:  1 -> 2 -> 3 -> 4 -> 5, k=2
        Output: 2 -> 1 -> 4 -> 3 -> 5

        Input:  1 -> 2 -> 3 -> 4 -> 5, k=3
        Output: 3 -> 2 -> 1 -> 4 -> 5

    Время: O(n)
    Память: O(1)
    """
    # Сначала проверим, есть ли k узлов для разворота
    count = 0
    curr = head
    while curr and count < k:
        curr = curr.next
        count += 1

    # Если узлов меньше k — возвращаем как есть
    if count < k:
        return head

    # Разворачиваем первые k узлов
    prev = None
    curr = head
    for _ in range(k):
        next_node = curr.next
        curr.next = prev
        prev = curr
        curr = next_node

    # head теперь стал хвостом развёрнутой группы
    # Рекурсивно обрабатываем остаток и соединяем
    head.next = reverse_k_group(curr, k)

    # prev — новая голова развёрнутой группы
    return prev


def is_palindrome(head: ListNode) -> bool:
    """
    Palindrome Linked List (LeetCode 234)
    Частота: ★★★

    Проверить, является ли список палиндромом.

    Пример:
        1 -> 2 -> 2 -> 1 → True
        1 -> 2 -> 3 → False

    Время: O(n)
    Память: O(1) — используем разворот второй половины!

    Идея:
    1. Найти середину списка (fast/slow pointers)
    2. Развернуть вторую половину
    3. Сравнить первую и вторую половины
    4. (Опционально) восстановить список
    """
    if not head or not head.next:
        return True

    # 1. Находим середину с помощью fast/slow
    slow = fast = head
    while fast.next and fast.next.next:
        slow = slow.next
        fast = fast.next.next

    # slow указывает на конец первой половины
    # slow.next — начало второй половины

    # 2. Разворачиваем вторую половину
    second_half = reverse_list(slow.next)

    # 3. Сравниваем
    first_half = head
    result = True
    while second_half:  # Вторая половина короче или равна
        if first_half.val != second_half.val:
            result = False
            break
        first_half = first_half.next
        second_half = second_half.next

    # 4. Восстанавливаем список (хороший тон на интервью)
    slow.next = reverse_list(slow.next)

    return result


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
    # Тест 1: базовый разворот
    head = list_to_linked([1, 2, 3, 4, 5])
    reversed_head = reverse_list(head)
    assert linked_to_list(reversed_head) == [5, 4, 3, 2, 1], "Test 1 failed"

    # Тест 2: пустой список
    assert reverse_list(None) is None, "Test 2 failed"

    # Тест 3: один элемент
    head = list_to_linked([1])
    assert linked_to_list(reverse_list(head)) == [1], "Test 3 failed"

    # Тест 4: два элемента
    head = list_to_linked([1, 2])
    assert linked_to_list(reverse_list(head)) == [2, 1], "Test 4 failed"

    # Тест рекурсивного подхода
    head = list_to_linked([1, 2, 3, 4, 5])
    reversed_head = reverse_list_recursive(head)
    assert linked_to_list(reversed_head) == [5, 4, 3, 2, 1], "Recursive test failed"

    # Тест reverse_between
    head = list_to_linked([1, 2, 3, 4, 5])
    result = reverse_between(head, 2, 4)
    assert linked_to_list(result) == [1, 4, 3, 2, 5], "Reverse between test failed"

    # Тест reverse_k_group
    head = list_to_linked([1, 2, 3, 4, 5])
    result = reverse_k_group(head, 2)
    assert linked_to_list(result) == [2, 1, 4, 3, 5], "Reverse k-group test failed"

    # Тест palindrome
    head = list_to_linked([1, 2, 2, 1])
    assert is_palindrome(head) == True, "Palindrome test 1 failed"

    head = list_to_linked([1, 2, 3])
    assert is_palindrome(head) == False, "Palindrome test 2 failed"

    print("Все тесты пройдены!")

    # Демонстрация
    print("\n--- Демонстрация ---")
    original = [1, 2, 3, 4, 5]
    head = list_to_linked(original)
    print(f"Оригинал: {original}")
    reversed_head = reverse_list(head)
    print(f"Развёрнутый: {linked_to_list(reversed_head)}")
