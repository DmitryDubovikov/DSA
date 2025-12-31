# Implement Queue using Stacks
# https://leetcode.com/problems/implement-queue-using-stacks/
# Частота на интервью: ★★★ (очень часто — базовая задача на понимание структур данных)
#
# ============================================================================
# ОПИСАНИЕ ЗАДАЧИ
# ============================================================================
# Реализовать очередь (FIFO) используя только два стека (LIFO).
#
# Операции очереди:
# - push(x): добавить элемент в конец очереди
# - pop(): удалить элемент из начала очереди и вернуть его
# - peek(): получить элемент из начала очереди без удаления
# - empty(): проверить, пуста ли очередь
#
# РАЗНИЦА МЕЖДУ СТЕКОМ И ОЧЕРЕДЬЮ:
# - Стек (Stack): LIFO — Last In First Out (последний вошёл, первый вышел)
# - Очередь (Queue): FIFO — First In First Out (первый вошёл, первый вышел)
#
# КЛЮЧЕВАЯ ИДЕЯ:
# Используем два стека для "переворачивания" порядка элементов.
# Когда нужно извлечь элемент, перекладываем все элементы из input_stack
# в output_stack — при этом порядок инвертируется!
#
# ВИЗУАЛИЗАЦИЯ:
# push(1), push(2), push(3):
#   input_stack = [1, 2, 3]  (3 на вершине)
#   output_stack = []
#
# pop():
#   Перекладываем: input_stack = [], output_stack = [3, 2, 1]  (1 на вершине!)
#   pop() возвращает 1 (первый добавленный!)
#
# ============================================================================


class MyQueue:
    """
    Очередь на двух стеках — подход с амортизированной O(1) сложностью.

    ИДЕЯ: "ленивое перекладывание"
    - input_stack: для добавления элементов (push)
    - output_stack: для извлечения элементов (pop/peek)
    - Перекладываем из input в output только когда output пуст

    Время:
    - push: O(1)
    - pop: амортизированное O(1), худший случай O(n)
    - peek: амортизированное O(1), худший случай O(n)
    - empty: O(1)

    Память: O(n)

    ПОЧЕМУ АМОРТИЗИРОВАННОЕ O(1)?
    Каждый элемент перекладывается из input в output ровно ОДИН раз.
    Для n операций суммарно O(n) перекладываний → O(1) на операцию.
    """

    def __init__(self):
        self.input_stack = []   # Сюда добавляем (push)
        self.output_stack = []  # Отсюда извлекаем (pop/peek)

    def push(self, x: int) -> None:
        """Добавить элемент в конец очереди."""
        # Просто добавляем в input_stack
        self.input_stack.append(x)

    def pop(self) -> int:
        """Удалить и вернуть элемент из начала очереди."""
        # Убеждаемся, что output_stack не пуст
        self._transfer_if_needed()
        return self.output_stack.pop()

    def peek(self) -> int:
        """Получить элемент из начала очереди без удаления."""
        self._transfer_if_needed()
        return self.output_stack[-1]

    def empty(self) -> bool:
        """Проверить, пуста ли очередь."""
        return len(self.input_stack) == 0 and len(self.output_stack) == 0

    def _transfer_if_needed(self) -> None:
        """
        Переложить элементы из input в output, если output пуст.

        При перекладывании порядок инвертируется:
        input [1, 2, 3] → output [3, 2, 1]
        Теперь 1 на вершине output и будет извлечён первым!
        """
        if not self.output_stack:
            while self.input_stack:
                self.output_stack.append(self.input_stack.pop())


# ============================================================================
# АЛЬТЕРНАТИВНАЯ РЕАЛИЗАЦИЯ: Всегда поддерживать порядок
# ============================================================================
# Частота на интервью: ★★☆ (могут попросить как альтернативу)
#
# Перекладываем при каждом push вместо pop.
# push: O(n), pop/peek: O(1)
# Менее эффективно, если push'ей больше чем pop'ов.
# ============================================================================

class MyQueuePushHeavy:
    """
    Очередь на двух стеках — версия с O(n) push.

    ИДЕЯ: поддерживаем правильный порядок в main_stack постоянно.
    При push: перекладываем всё в temp, добавляем новый, перекладываем обратно.

    Время:
    - push: O(n)
    - pop: O(1)
    - peek: O(1)
    - empty: O(1)

    Когда использовать: если операций pop/peek значительно больше, чем push.
    """

    def __init__(self):
        self.main_stack = []  # Хранит элементы в порядке очереди (front на вершине)
        self.temp_stack = []  # Временный стек для перекладывания

    def push(self, x: int) -> None:
        """
        Добавить элемент в конец очереди.
        O(n) — перекладываем все элементы туда-сюда.
        """
        # Перекладываем все элементы в temp
        while self.main_stack:
            self.temp_stack.append(self.main_stack.pop())

        # Добавляем новый элемент (он будет на дне main_stack)
        self.main_stack.append(x)

        # Перекладываем обратно
        while self.temp_stack:
            self.main_stack.append(self.temp_stack.pop())

    def pop(self) -> int:
        """Удалить и вернуть элемент из начала очереди. O(1)."""
        return self.main_stack.pop()

    def peek(self) -> int:
        """Получить элемент из начала очереди. O(1)."""
        return self.main_stack[-1]

    def empty(self) -> bool:
        """Проверить, пуста ли очередь."""
        return len(self.main_stack) == 0


# ============================================================================
# СВЯЗАННАЯ ЗАДАЧА: Implement Stack using Queues (LeetCode 225)
# ============================================================================
# Частота на интервью: ★★★ (очень часто — парная задача)
#
# Обратная задача: реализовать стек с помощью очередей.
# ============================================================================

from collections import deque


class MyStack:
    """
    Стек на одной очереди.

    ИДЕЯ: при push "прокручиваем" очередь, чтобы новый элемент оказался в начале.

    Время:
    - push: O(n) — прокручиваем всю очередь
    - pop: O(1)
    - top: O(1)
    - empty: O(1)

    Можно реализовать с двумя очередями, но одной достаточно!
    """

    def __init__(self):
        self.queue = deque()

    def push(self, x: int) -> None:
        """
        Добавить элемент на вершину стека.
        Прокручиваем очередь, чтобы новый элемент был первым.
        """
        self.queue.append(x)

        # Прокручиваем: перемещаем все элементы (кроме нового) в конец
        # После этого новый элемент будет первым в очереди
        for _ in range(len(self.queue) - 1):
            self.queue.append(self.queue.popleft())

    def pop(self) -> int:
        """Удалить и вернуть элемент с вершины стека."""
        return self.queue.popleft()

    def top(self) -> int:
        """Получить элемент с вершины стека."""
        return self.queue[0]

    def empty(self) -> bool:
        """Проверить, пуст ли стек."""
        return len(self.queue) == 0


class MyStackTwoQueues:
    """
    Стек на двух очередях — классический подход.

    ИДЕЯ: при push перекладываем все элементы из основной очереди
    во вспомогательную, добавляем новый, перекладываем обратно.

    Такой же результат, как с одной очередью, но менее элегантно.
    """

    def __init__(self):
        self.q1 = deque()  # Основная очередь
        self.q2 = deque()  # Вспомогательная

    def push(self, x: int) -> None:
        """Добавить элемент на вершину стека."""
        # Добавляем в пустую q2
        self.q2.append(x)

        # Перекладываем всё из q1 в q2
        while self.q1:
            self.q2.append(self.q1.popleft())

        # Меняем местами q1 и q2
        self.q1, self.q2 = self.q2, self.q1

    def pop(self) -> int:
        """Удалить и вернуть элемент с вершины стека."""
        return self.q1.popleft()

    def top(self) -> int:
        """Получить элемент с вершины стека."""
        return self.q1[0]

    def empty(self) -> bool:
        """Проверить, пуст ли стек."""
        return len(self.q1) == 0


# ============================================================================
# ПРОДВИНУТЫЕ ВАРИАЦИИ
# ============================================================================

# ----------------------------------------------------------------------------
# Circular Queue (LeetCode 622)
# ----------------------------------------------------------------------------
# Частота на интервью: ★★☆ (средне — часто в системных интервью)

class MyCircularQueue:
    """
    Кольцевая очередь фиксированного размера.

    Используем массив фиксированного размера и два указателя (front, rear).
    Когда достигаем конца массива — "оборачиваемся" в начало.

    Время: O(1) для всех операций
    Память: O(k) — фиксированный размер

    Применение: буферы, потоковая обработка, rate limiting.
    """

    def __init__(self, k: int):
        self.data = [None] * k
        self.size = k
        self.front = 0
        self.rear = -1
        self.count = 0

    def enQueue(self, value: int) -> bool:
        """Добавить элемент в конец очереди."""
        if self.isFull():
            return False

        # Двигаем rear вперёд с "оборачиванием"
        self.rear = (self.rear + 1) % self.size
        self.data[self.rear] = value
        self.count += 1
        return True

    def deQueue(self) -> bool:
        """Удалить элемент из начала очереди."""
        if self.isEmpty():
            return False

        # Двигаем front вперёд с "оборачиванием"
        self.front = (self.front + 1) % self.size
        self.count -= 1
        return True

    def Front(self) -> int:
        """Получить элемент из начала очереди."""
        if self.isEmpty():
            return -1
        return self.data[self.front]

    def Rear(self) -> int:
        """Получить элемент из конца очереди."""
        if self.isEmpty():
            return -1
        return self.data[self.rear]

    def isEmpty(self) -> bool:
        """Проверить, пуста ли очередь."""
        return self.count == 0

    def isFull(self) -> bool:
        """Проверить, заполнена ли очередь."""
        return self.count == self.size


# ----------------------------------------------------------------------------
# Deque (Double-ended Queue) — LeetCode 641
# ----------------------------------------------------------------------------
# Частота на интервью: ★★☆ (средне)

class MyCircularDeque:
    """
    Кольцевая двусторонняя очередь (deque) фиксированного размера.

    Позволяет добавлять/удалять с обоих концов за O(1).
    """

    def __init__(self, k: int):
        self.data = [None] * k
        self.size = k
        self.front = 0
        self.rear = -1
        self.count = 0

    def insertFront(self, value: int) -> bool:
        """Добавить элемент в начало."""
        if self.isFull():
            return False

        # Двигаем front назад с "оборачиванием"
        self.front = (self.front - 1) % self.size
        self.data[self.front] = value
        self.count += 1
        return True

    def insertLast(self, value: int) -> bool:
        """Добавить элемент в конец."""
        if self.isFull():
            return False

        self.rear = (self.rear + 1) % self.size
        self.data[self.rear] = value
        self.count += 1
        return True

    def deleteFront(self) -> bool:
        """Удалить элемент из начала."""
        if self.isEmpty():
            return False

        self.front = (self.front + 1) % self.size
        self.count -= 1
        return True

    def deleteLast(self) -> bool:
        """Удалить элемент из конца."""
        if self.isEmpty():
            return False

        self.rear = (self.rear - 1) % self.size
        self.count -= 1
        return True

    def getFront(self) -> int:
        """Получить элемент из начала."""
        return -1 if self.isEmpty() else self.data[self.front]

    def getRear(self) -> int:
        """Получить элемент из конца."""
        return -1 if self.isEmpty() else self.data[self.rear]

    def isEmpty(self) -> bool:
        return self.count == 0

    def isFull(self) -> bool:
        return self.count == self.size


# ============================================================================
# ШПАРГАЛКА: Стеки и очереди
# ============================================================================
#
# ОСНОВНЫЕ СТРУКТУРЫ:
# - Stack (стек): LIFO — push/pop с одного конца
# - Queue (очередь): FIFO — push в конец, pop из начала
# - Deque: push/pop с обоих концов
#
# ПРЕОБРАЗОВАНИЯ:
# - Queue из 2 стеков: O(1) амортизированно (ленивое перекладывание)
# - Stack из 1 очереди: O(n) push, O(1) pop (прокручивание)
#
# КОЛЬЦЕВЫЕ СТРУКТУРЫ:
# - Используют фиксированный массив
# - Индексы "оборачиваются": i = (i + 1) % size
# - Эффективны по памяти для буферов
#
# КОГДА ИСПОЛЬЗОВАТЬ:
# - Стек: отмена операций, парсинг скобок, DFS
# - Очередь: BFS, буферизация, порядок обработки
# - Deque: sliding window, palindrome check
#
# ============================================================================


# Tests
if __name__ == "__main__":
    # Тест основной реализации MyQueue
    print("=== Тест MyQueue (амортизированный O(1)) ===")
    queue = MyQueue()
    queue.push(1)
    queue.push(2)
    assert queue.peek() == 1, "peek должен вернуть 1"
    assert queue.pop() == 1, "pop должен вернуть 1"
    assert queue.empty() == False, "очередь не пуста"
    assert queue.pop() == 2, "pop должен вернуть 2"
    assert queue.empty() == True, "очередь пуста"
    print("MyQueue: OK")

    # Тест с большим количеством операций
    print("\n=== Тест MyQueue (много операций) ===")
    queue2 = MyQueue()
    for i in range(1000):
        queue2.push(i)
    for i in range(1000):
        assert queue2.pop() == i, f"Ожидался {i}"
    print("MyQueue (1000 элементов): OK")

    # Тест MyQueuePushHeavy
    print("\n=== Тест MyQueuePushHeavy ===")
    queue3 = MyQueuePushHeavy()
    queue3.push(1)
    queue3.push(2)
    queue3.push(3)
    assert queue3.pop() == 1
    assert queue3.peek() == 2
    assert queue3.pop() == 2
    assert queue3.pop() == 3
    assert queue3.empty() == True
    print("MyQueuePushHeavy: OK")

    # Тест MyStack (стек на очереди)
    print("\n=== Тест MyStack (на одной очереди) ===")
    stack = MyStack()
    stack.push(1)
    stack.push(2)
    assert stack.top() == 2, "top должен вернуть 2"
    assert stack.pop() == 2, "pop должен вернуть 2"
    assert stack.empty() == False
    assert stack.pop() == 1
    assert stack.empty() == True
    print("MyStack: OK")

    # Тест MyStackTwoQueues
    print("\n=== Тест MyStackTwoQueues ===")
    stack2 = MyStackTwoQueues()
    stack2.push(1)
    stack2.push(2)
    stack2.push(3)
    assert stack2.pop() == 3
    assert stack2.top() == 2
    assert stack2.pop() == 2
    print("MyStackTwoQueues: OK")

    # Тест MyCircularQueue
    print("\n=== Тест MyCircularQueue ===")
    cq = MyCircularQueue(3)
    assert cq.enQueue(1) == True
    assert cq.enQueue(2) == True
    assert cq.enQueue(3) == True
    assert cq.enQueue(4) == False  # Полная
    assert cq.Rear() == 3
    assert cq.isFull() == True
    assert cq.deQueue() == True
    assert cq.enQueue(4) == True  # Теперь можно
    assert cq.Rear() == 4
    assert cq.Front() == 2
    print("MyCircularQueue: OK")

    # Тест MyCircularDeque
    print("\n=== Тест MyCircularDeque ===")
    cd = MyCircularDeque(3)
    assert cd.insertLast(1) == True
    assert cd.insertLast(2) == True
    assert cd.insertFront(3) == True
    assert cd.insertFront(4) == False  # Полный
    assert cd.getRear() == 2
    assert cd.isFull() == True
    assert cd.deleteLast() == True
    assert cd.insertFront(4) == True
    assert cd.getFront() == 4
    print("MyCircularDeque: OK")

    print("\n" + "=" * 50)
    print("Все тесты пройдены!")
    print("=" * 50)

    # Демонстрация
    print("\n--- Демонстрация MyQueue ---")
    demo = MyQueue()
    operations = [
        ("push", 1),
        ("push", 2),
        ("push", 3),
        ("peek", None),
        ("pop", None),
        ("peek", None),
        ("pop", None),
        ("empty", None),
        ("pop", None),
        ("empty", None),
    ]

    print("Операции:")
    for op, val in operations:
        if op == "push":
            demo.push(val)
            print(f"  push({val}) -> input={demo.input_stack}, output={demo.output_stack}")
        elif op == "pop":
            result = demo.pop()
            print(f"  pop() = {result} -> input={demo.input_stack}, output={demo.output_stack}")
        elif op == "peek":
            result = demo.peek()
            print(f"  peek() = {result} -> input={demo.input_stack}, output={demo.output_stack}")
        elif op == "empty":
            result = demo.empty()
            print(f"  empty() = {result}")
