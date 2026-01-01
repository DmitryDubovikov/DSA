# DSA Шпаргалка — Быстрое освежение перед интервью

> Читай за 10-15 минут до интервью, чтобы освежить все паттерны и лайфхаки.

---

## 1. Two Sum — HashMap для O(1) поиска

```python
def two_sum(nums, target):
    seen = {}  # число -> индекс
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []
```

### Ключевые идеи:
- **Complement**: если `a + b = target`, то `b = target - a`
- **Добавляй ПОСЛЕ проверки** — чтобы не использовать элемент дважды
- **O(n) время, O(n) память**

### Лайфхаки:
- Если массив **отсортирован** → Two Pointers (O(1) память)
- Для **всех пар** → храни список индексов: `defaultdict(list)`
- **3Sum** = фиксируй первый элемент + Two Sum на остатке

### Частые ошибки:
- Забыть проверить `complement in seen` ПЕРЕД добавлением `seen[num] = i`
- Вернуть значения вместо индексов

---

## 2. Valid Parentheses — Stack для matching

```python
def is_valid(s):
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}

    for char in s:
        if char in mapping:  # закрывающая скобка
            if not stack or stack[-1] != mapping[char]:
                return False
            stack.pop()
        else:  # открывающая скобка
            stack.append(char)

    return len(stack) == 0
```

### Ключевые идеи:
- **Stack = LIFO** — последняя открытая должна закрыться первой
- **Mapping**: закрывающая → открывающая
- В конце стек должен быть **пустой**

### Лайфхаки:
- Если только один тип скобок `()` → просто счётчик: `+1` для `(`, `-1` для `)`
- **Generate Parentheses** (backtracking):
  - Можно добавить `(` если `open < n`
  - Можно добавить `)` если `close < open`

### Частые ошибки:
- Забыть проверить `if not stack` перед `stack[-1]`
- Забыть проверить `len(stack) == 0` в конце

---

## 3. Sliding Window Maximum — Monotonic Deque

```python
from collections import deque

def max_sliding_window(nums, k):
    result = []
    dq = deque()  # храним ИНДЕКСЫ!

    for i in range(len(nums)):
        # Удаляем индексы вне окна
        while dq and dq[0] <= i - k:
            dq.popleft()

        # Удаляем меньшие элементы с конца
        while dq and nums[dq[-1]] < nums[i]:
            dq.pop()

        dq.append(i)

        # Записываем результат после формирования первого окна
        if i >= k - 1:
            result.append(nums[dq[0]])

    return result
```

### Ключевые идеи:
- **Monotonic Deque** — элементы в убывающем порядке
- Храним **ИНДЕКСЫ**, не значения!
- Голова deque = максимум текущего окна
- **O(n)** — каждый элемент добавляется/удаляется максимум 1 раз

### Почему работает:
- Если `nums[j] >= nums[i]` и `j > i`, то `nums[i]` никогда не будет максимумом
- Он выйдет из окна раньше, чем `nums[j]`

### Лайфхаки:
- Для **минимума** — возрастающая deque (`nums[dq[-1]] > nums[i]`)
- **Next Greater Element**: похожий паттерн со стеком
- **Daily Temperatures**: monotonic stack (убывающий)

### Частые ошибки:
- Хранить значения вместо индексов
- Забыть `i >= k - 1` для начала записи результата
- Перепутать `popleft()` и `pop()`

---

## 4. Reverse Linked List — 3 указателя

```python
def reverse_list(head):
    prev = None
    curr = head

    while curr:
        next_temp = curr.next  # сохраняем
        curr.next = prev       # разворачиваем
        prev = curr            # двигаем prev
        curr = next_temp       # двигаем curr

    return prev
```

### Визуализация:
```
До:    1 -> 2 -> 3 -> None
       ↑
      curr

После: None <- 1 <- 2 <- 3
                         ↑
                        prev
```

### Ключевые идеи:
- **3 указателя**: `prev`, `curr`, `next_temp`
- Порядок операций: сохрани → разверни → сдвинь → сдвинь
- Возвращаем `prev` (новый head)

### Лайфхаки:
- **Reverse between L and R**: дойди до L-1, разверни участок, соедини
- **Palindrome**: найди середину (fast/slow), разверни вторую половину, сравни
- **Reverse K-Group**: разворачивай группами, соединяй

### Частые ошибки:
- Забыть сохранить `next_temp` перед изменением `curr.next`
- Вернуть `curr` вместо `prev`

---

## 5. Tree Traversals — DFS и BFS

### Inorder (Left → Root → Right) — для BST даёт отсортированный порядок
```python
def inorder(root):
    if not root:
        return []
    return inorder(root.left) + [root.val] + inorder(root.right)
```

### Preorder (Root → Left → Right) — для сериализации
```python
def preorder(root):
    if not root:
        return []
    return [root.val] + preorder(root.left) + preorder(root.right)
```

### Level Order (BFS) — по уровням
```python
from collections import deque

def level_order(root):
    if not root:
        return []

    result = []
    queue = deque([root])

    while queue:
        level = []
        for _ in range(len(queue)):  # важно: фиксируем размер!
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level)

    return result
```

### Лайфхаки:
- **Inorder + BST** = отсортированный массив
- **Preorder** = корень первый (для восстановления дерева)
- **Postorder** = корень последний (для удаления дерева)
- **Zigzag**: чередуй направление или reverse каждый чётный уровень

---

## 6. Lowest Common Ancestor (LCA)

```python
def lowest_common_ancestor(root, p, q):
    if not root or root == p or root == q:
        return root

    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)

    if left and right:
        return root  # p и q в разных поддеревьях

    return left or right
```

### Ключевые идеи:
- **Base case**: если нашли p или q (или None) — возвращаем
- **Рекурсия**: ищем в левом и правом поддереве
- Если оба нашли что-то → текущий узел = LCA
- Если только один → LCA глубже

### Лайфхаки:
- Для **BST**: используй свойство BST
  - Оба меньше → иди влево
  - Оба больше → иди вправо
  - Разделились → текущий = LCA
- **С parent указателями**: как пересечение связных списков

### Частые ошибки:
- Забыть проверить `root == p or root == q` в base case
- Неправильно обработать случай `left and right`

---

## 7. Kth Largest Element — Min-Heap размера K

```python
import heapq

def find_kth_largest(nums, k):
    # Min-heap размера k — на вершине k-й наибольший
    heap = []

    for num in nums:
        heapq.heappush(heap, num)
        if len(heap) > k:
            heapq.heappop(heap)  # удаляем минимум

    return heap[0]  # k-й наибольший
```

### Ключевые идеи:
- **Min-heap размера K** → на вершине K-й наибольший
- Все элементы в heap >= вершины
- **O(n log k)** время

### QuickSelect — O(n) в среднем:
```python
def quick_select(nums, k):
    k = len(nums) - k  # k-й наибольший = (n-k)-й наименьший

    def partition(left, right):
        pivot = nums[right]
        i = left
        for j in range(left, right):
            if nums[j] < pivot:
                nums[i], nums[j] = nums[j], nums[i]
                i += 1
        nums[i], nums[right] = nums[right], nums[i]
        return i

    left, right = 0, len(nums) - 1
    while True:
        pivot_idx = partition(left, right)
        if pivot_idx == k:
            return nums[k]
        elif pivot_idx < k:
            left = pivot_idx + 1
        else:
            right = pivot_idx - 1
```

### Лайфхаки:
- **Top K Frequent**: Counter + heap или bucket sort
- **K Closest Points**: heap по расстоянию
- **Merge K Sorted Lists**: heap из голов списков
- Python `heapq` — **min-heap**! Для max-heap храни `-value`

### Частые ошибки:
- Перепутать min-heap и max-heap
- Забыть что K-й наибольший = (n-K)-й наименьший для QuickSelect

---

## 8. Number of Islands — DFS/BFS на матрице

```python
def num_islands(grid):
    if not grid:
        return 0

    rows, cols = len(grid), len(grid[0])
    count = 0

    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == '0':
            return

        grid[r][c] = '0'  # помечаем как посещённую

        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                count += 1
                dfs(r, c)

    return count
```

### Ключевые идеи:
- **Flood Fill**: "затопляем" остров, меняя '1' на '0'
- **4 направления**: вверх, вниз, влево, вправо
- Каждый остров = одна компонента связности

### Лайфхаки:
- **Directions**: `directions = [(0,1), (0,-1), (1,0), (-1,0)]`
- **Max Area**: возвращай размер из DFS, считай площадь
- **Surrounded Regions**: инвертируй — сначала пометь "безопасные" с границ
- **Union-Find**: альтернатива для динамических задач

### Паттерн 4 направлений:
```python
directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
for dr, dc in directions:
    nr, nc = r + dr, c + dc
    if 0 <= nr < rows and 0 <= nc < cols:
        # обработка соседа
```

### Частые ошибки:
- Забыть проверить границы
- Не пометить клетку перед рекурсией (бесконечный цикл)
- Для BFS: не пометить СРАЗУ при добавлении в очередь

---

## 9. Course Schedule — Топологическая сортировка

### BFS (Алгоритм Кана) — проще для интервью:
```python
from collections import deque, defaultdict

def can_finish(numCourses, prerequisites):
    graph = defaultdict(list)
    in_degree = [0] * numCourses

    for course, prereq in prerequisites:
        graph[prereq].append(course)
        in_degree[course] += 1

    # Начинаем с курсов без prerequisites
    queue = deque([c for c in range(numCourses) if in_degree[c] == 0])
    processed = 0

    while queue:
        course = queue.popleft()
        processed += 1

        for next_course in graph[course]:
            in_degree[next_course] -= 1
            if in_degree[next_course] == 0:
                queue.append(next_course)

    return processed == numCourses
```

### DFS (Три цвета) — для обнаружения циклов:
```python
def can_finish_dfs(numCourses, prerequisites):
    graph = defaultdict(list)
    for course, prereq in prerequisites:
        graph[prereq].append(course)

    WHITE, GRAY, BLACK = 0, 1, 2
    color = [WHITE] * numCourses

    def has_cycle(course):
        color[course] = GRAY  # в процессе

        for next_course in graph[course]:
            if color[next_course] == GRAY:  # цикл!
                return True
            if color[next_course] == WHITE and has_cycle(next_course):
                return True

        color[course] = BLACK  # завершено
        return False

    for course in range(numCourses):
        if color[course] == WHITE and has_cycle(course):
            return False

    return True
```

### Ключевые идеи:
- **Топологическая сортировка** возможна только в DAG (без циклов)
- **BFS (Кан)**: снимаем вершины с in-degree = 0
- **DFS (Тарьян)**: три цвета — WHITE/GRAY/BLACK
  - GRAY → GRAY = цикл (back edge)

### Лайфхаки:
- **Course Schedule II**: добавляй в result при обработке (BFS) или после DFS (reverse)
- **Alien Dictionary**: построй граф из пар соседних слов
- **Minimum Semesters**: BFS по уровням, считай уровни

### Частые ошибки:
- Забыть про несвязные компоненты (запускать из всех WHITE вершин)
- В DFS: добавлять в результат ДО обработки соседей (нужно ПОСЛЕ)

---

## Универсальные лайфхаки

### Время и память:
| Структура | Поиск | Вставка | Удаление |
|-----------|-------|---------|----------|
| Array | O(n) | O(n) | O(n) |
| HashMap | O(1)* | O(1)* | O(1)* |
| Heap | O(n) | O(log n) | O(log n) |
| BST (сбалансированное) | O(log n) | O(log n) | O(log n) |

### Когда что использовать:
- **O(1) поиск** → HashMap или Set
- **Top-K** → Heap размера K
- **Отсортированный порядок** → BST или сортировка
- **LIFO** → Stack
- **FIFO** → Queue (deque)
- **Два конца** → Deque
- **Matching пар** → Stack
- **Связанные компоненты** → DFS/BFS или Union-Find

### Python-специфичные:
```python
from collections import deque, defaultdict, Counter
import heapq

# Deque — O(1) с обоих концов
dq = deque()
dq.append(x)      # справа
dq.appendleft(x)  # слева
dq.pop()          # справа
dq.popleft()      # слева

# Heap — min-heap
heapq.heappush(heap, x)
heapq.heappop(heap)
heap[0]  # минимум

# Для max-heap — храни -x
heapq.heappush(heap, -x)
-heapq.heappop(heap)

# Counter — подсчёт частот
count = Counter(arr)
count.most_common(k)  # top-k
```

---

## Чеклист перед интервью

- [ ] HashMap для O(1) поиска (Two Sum)
- [ ] Stack для matching (Parentheses)
- [ ] Monotonic Deque для min/max в окне
- [ ] 3 указателя для linked list (prev, curr, next)
- [ ] DFS: рекурсия или стек
- [ ] BFS: очередь + visited
- [ ] Tree traversals: in/pre/post/level
- [ ] Heap для top-K задач
- [ ] Топ. сортировка: in-degree (BFS) или три цвета (DFS)
- [ ] 4 направления для матрицы: `[(0,1), (0,-1), (1,0), (-1,0)]`

---

*Удачи на интервью!* 🎯
