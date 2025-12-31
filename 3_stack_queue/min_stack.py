# Min Stack
# https://leetcode.com/problems/min-stack/
# Частота на интервью: ★★★ (очень часто — базовая задача на структуры данных)
#
# ============================================================================
# ОПИСАНИЕ ЗАДАЧИ
# ============================================================================
# Реализовать стек, который поддерживает операции push, pop, top и получение
# минимального элемента за O(1).
#
# Методы:
# - push(val): добавить элемент в стек
# - pop(): удалить верхний элемент
# - top(): получить верхний элемент
# - getMin(): получить минимальный элемент в стеке
#
# Все операции должны работать за O(1)!
#
# КЛЮЧЕВАЯ ИДЕЯ:
# Храним пару (значение, минимум_на_момент_добавления) для каждого элемента.
# Это позволяет при удалении элемента автоматически "восстановить" правильный
# минимум без пересчёта.
#
# ПОЧЕМУ ЭТО РАБОТАЕТ:
# Когда мы добавляем элемент, мы знаем текущий минимум.
# Когда мы удаляем элемент, минимум "под ним" уже сохранён.
# ============================================================================


class MinStack:
    """
    Стек с поддержкой получения минимума за O(1).

    Подход: храним пары (value, current_min) в основном стеке.

    Время: O(1) для всех операций
    Память: O(n) — храним n пар
    """

    def __init__(self):
        # Стек хранит кортежи (значение, минимум_на_этот_момент)
        self.stack = []

    def push(self, val: int) -> None:
        # Если стек пуст, минимум = само значение
        # Иначе минимум = min(новое значение, текущий минимум)
        if not self.stack:
            current_min = val
        else:
            current_min = min(val, self.stack[-1][1])

        self.stack.append((val, current_min))

    def pop(self) -> None:
        # Просто удаляем верхний элемент
        # Минимум автоматически "восстановится" из предыдущего элемента
        self.stack.pop()

    def top(self) -> int:
        # Возвращаем значение (первый элемент кортежа)
        return self.stack[-1][0]

    def getMin(self) -> int:
        # Возвращаем минимум (второй элемент кортежа)
        return self.stack[-1][1]


# ============================================================================
# АЛЬТЕРНАТИВНАЯ РЕАЛИЗАЦИЯ: Два стека
# ============================================================================
# Частота на интервью: ★★☆ (могут попросить как follow-up)
#
# Используем отдельный стек для хранения минимумов.
# Экономит память, если много повторяющихся минимумов.
# ============================================================================

class MinStackTwoStacks:
    """
    Альтернативная реализация с двумя стеками.

    Подход: основной стек + стек минимумов.
    Добавляем в min_stack только когда новый элемент <= текущему минимуму.

    Время: O(1) для всех операций
    Память: O(n) в худшем случае, но часто лучше при повторяющихся минимумах
    """

    def __init__(self):
        self.stack = []      # Основной стек значений
        self.min_stack = []  # Стек минимумов

    def push(self, val: int) -> None:
        self.stack.append(val)

        # Добавляем в min_stack если:
        # - min_stack пуст, ИЛИ
        # - новое значение <= текущему минимуму
        # Важно: используем <=, а не <, чтобы корректно обрабатывать дубликаты!
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)

    def pop(self) -> None:
        # Если удаляемый элемент равен текущему минимуму,
        # удаляем и из min_stack
        if self.stack[-1] == self.min_stack[-1]:
            self.min_stack.pop()
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]


# ============================================================================
# ПРОДВИНУТАЯ ВЕРСИЯ: Стек с частотами минимумов
# ============================================================================
# Частота на интервью: ★☆☆ (редко — для оптимизации памяти)
#
# Оптимизация для случаев, когда много одинаковых минимальных значений.
# Храним (min_value, count) вместо дублирования значений.
# ============================================================================

class MinStackOptimized:
    """
    Оптимизированная версия: храним счётчик для минимумов.

    Экономит память при большом количестве одинаковых минимумов.
    Например: push(1), push(1), push(1), push(1)...
    Вместо min_stack = [1, 1, 1, 1] храним [(1, 4)]

    Время: O(1) для всех операций
    Память: O(n) в худшем случае, но часто значительно лучше
    """

    def __init__(self):
        self.stack = []
        self.min_stack = []  # Хранит (value, count)

    def push(self, val: int) -> None:
        self.stack.append(val)

        if not self.min_stack:
            self.min_stack.append((val, 1))
        elif val < self.min_stack[-1][0]:
            # Новый минимум
            self.min_stack.append((val, 1))
        elif val == self.min_stack[-1][0]:
            # Тот же минимум — увеличиваем счётчик
            min_val, count = self.min_stack.pop()
            self.min_stack.append((min_val, count + 1))
        # Если val > текущего минимума — ничего не делаем с min_stack

    def pop(self) -> None:
        val = self.stack.pop()

        if val == self.min_stack[-1][0]:
            min_val, count = self.min_stack.pop()
            if count > 1:
                self.min_stack.append((min_val, count - 1))

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1][0]


# ============================================================================
# СВЯЗАННАЯ ЗАДАЧА: Max Stack (LeetCode 716)
# ============================================================================
# Частота на интервью: ★★☆ (средне — LinkedIn любит эту задачу)
#
# То же самое, но для максимума. Дополнительно требуется операция popMax().
# popMax() сложнее, так как максимум может быть не на вершине!
# ============================================================================

class MaxStack:
    """
    Стек с поддержкой получения и удаления максимума.

    Операции:
    - push(x): добавить элемент
    - pop(): удалить верхний элемент
    - top(): получить верхний элемент
    - peekMax(): получить максимум
    - popMax(): удалить максимум и вернуть его

    СЛОЖНОСТЬ popMax():
    Максимум может быть где угодно в стеке, поэтому нужно:
    1. Выталкивать элементы до максимума
    2. Удалить максимум
    3. Вернуть элементы обратно

    Время: O(n) для popMax(), O(1) для остальных
    Память: O(n)
    """

    def __init__(self):
        self.stack = []      # Основной стек
        self.max_stack = []  # Стек максимумов

    def push(self, x: int) -> None:
        self.stack.append(x)

        if not self.max_stack or x >= self.max_stack[-1]:
            self.max_stack.append(x)
        else:
            # Храним текущий максимум (не обновляем)
            self.max_stack.append(self.max_stack[-1])

    def pop(self) -> int:
        self.max_stack.pop()
        return self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def peekMax(self) -> int:
        return self.max_stack[-1]

    def popMax(self) -> int:
        """Удалить и вернуть максимальный элемент."""
        max_val = self.max_stack[-1]

        # Временно храним элементы, которые выше максимума
        buffer = []

        # Выталкиваем элементы до максимума
        while self.stack[-1] != max_val:
            buffer.append(self.pop())

        # Удаляем сам максимум
        self.pop()

        # Возвращаем элементы обратно
        while buffer:
            self.push(buffer.pop())

        return max_val


# ============================================================================
# ШПАРГАЛКА: Паттерны задач на стек с min/max
# ============================================================================
#
# 1. Хранение пар (value, auxiliary_info):
#    - MinStack: (value, current_min)
#    - Можно хранить любую доп. информацию
#
# 2. Два стека (основной + вспомогательный):
#    - Экономит память при определённых паттернах данных
#    - Нужно аккуратно обрабатывать дубликаты (<=, а не <)
#
# 3. Стек с частотами:
#    - Для оптимизации при множестве повторений
#    - Храним (value, count) вместо дублирования
#
# 4. popMax/popMin:
#    - Требует O(n) времени в простой реализации
#    - Для O(log n) нужна более сложная структура (heap + lazy deletion)
#
# ============================================================================


# Tests
if __name__ == "__main__":
    # Тест основной реализации MinStack
    print("=== Тест MinStack (пары) ===")
    min_stack = MinStack()
    min_stack.push(-2)
    min_stack.push(0)
    min_stack.push(-3)
    assert min_stack.getMin() == -3, "getMin должен вернуть -3"
    min_stack.pop()
    assert min_stack.top() == 0, "top должен вернуть 0"
    assert min_stack.getMin() == -2, "getMin должен вернуть -2"
    print("MinStack: OK")

    # Тест реализации с двумя стеками
    print("\n=== Тест MinStackTwoStacks ===")
    min_stack2 = MinStackTwoStacks()
    min_stack2.push(-2)
    min_stack2.push(0)
    min_stack2.push(-3)
    assert min_stack2.getMin() == -3
    min_stack2.pop()
    assert min_stack2.top() == 0
    assert min_stack2.getMin() == -2

    # Тест с дубликатами минимума
    min_stack2.push(-2)
    min_stack2.push(-2)
    assert min_stack2.getMin() == -2
    min_stack2.pop()
    assert min_stack2.getMin() == -2
    min_stack2.pop()
    assert min_stack2.getMin() == -2
    print("MinStackTwoStacks: OK")

    # Тест оптимизированной версии
    print("\n=== Тест MinStackOptimized ===")
    min_stack3 = MinStackOptimized()
    for _ in range(100):
        min_stack3.push(1)
    assert min_stack3.getMin() == 1
    min_stack3.push(0)
    assert min_stack3.getMin() == 0
    min_stack3.pop()
    assert min_stack3.getMin() == 1
    print("MinStackOptimized: OK")

    # Тест MaxStack
    print("\n=== Тест MaxStack ===")
    max_stack = MaxStack()
    max_stack.push(5)
    max_stack.push(1)
    max_stack.push(5)
    assert max_stack.top() == 5
    assert max_stack.peekMax() == 5
    assert max_stack.popMax() == 5
    assert max_stack.peekMax() == 5
    assert max_stack.top() == 1
    max_stack.pop()
    assert max_stack.top() == 5
    print("MaxStack: OK")

    print("\n" + "=" * 50)
    print("Все тесты пройдены!")
    print("=" * 50)

    # Демонстрация
    print("\n--- Демонстрация MinStack ---")
    demo = MinStack()
    operations = [
        ("push", 3),
        ("push", 5),
        ("push", 2),
        ("push", 1),
        ("getMin", None),
        ("pop", None),
        ("getMin", None),
        ("pop", None),
        ("getMin", None),
    ]

    for op, val in operations:
        if op == "push":
            demo.push(val)
            print(f"push({val}) -> стек обновлён, min = {demo.getMin()}")
        elif op == "pop":
            demo.pop()
            print(f"pop() -> элемент удалён, min = {demo.getMin()}")
        elif op == "getMin":
            print(f"getMin() = {demo.getMin()}")
