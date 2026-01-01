# Must Know DSA — Критически важные задачи для интервью

Этот раздел содержит **самые важные и часто встречающиеся задачи** на технических интервью.
Выбор основан на частоте появления в FAANG компаниях и фундаментальности паттернов.

---

## Сводная таблица выбранных задач

| Папка | Файл | Задача (LeetCode) | LC Сложность | Реальная сложность | Почему выбрана |
|-------|------|-------------------|--------------|-------------------|----------------|
| 1_arrays_hashmap | two_sum.py | Two Sum (#1) | Easy | ⭐⭐ (2/5) | #1 задача на LeetCode, базовый паттерн HashMap |
| 2_strings | valid_parentheses.py | Valid Parentheses (#20) | Easy | ⭐⭐ (2/5) | Классика на Stack, спрашивают в 90% интервью |
| 3_stack_queue | sliding_window_maximum.py | Sliding Window Maximum (#239) | Hard | ⭐⭐⭐⭐ (4/5) | Паттерн Monotonic Deque, любят Google/Amazon |
| 4_linked_list | reverse_list.py | Reverse Linked List (#206) | Easy | ⭐⭐ (2/5) | Абсолютная классика, 100% must know |
| 5_trees | dfs_bfs_traversal.py | Tree Traversals | Easy/Medium | ⭐⭐⭐ (3/5) | Фундамент для всех задач на деревья |
| 5_trees | lowest_common_ancestor.py | LCA (#236) | Medium | ⭐⭐⭐ (3/5) | Топ-5 задач на деревья, рекурсивное мышление |
| 6_heap | kth_largest.py | Kth Largest (#215) | Medium | ⭐⭐⭐ (3/5) | Паттерн Min-Heap размера K + QuickSelect |
| 7_graphs | number_of_islands.py | Number of Islands (#200) | Medium | ⭐⭐⭐ (3/5) | #1 задача на графы, DFS/BFS на матрице |
| 7_graphs | course_schedule.py | Course Schedule (#207) | Medium | ⭐⭐⭐⭐ (4/5) | Топологическая сортировка, обнаружение циклов |

---

## Подробный разбор по категориям

### 1. Arrays & HashMap — `two_sum.py`

**Выбрана: Two Sum (LeetCode #1)**

- **LeetCode сложность:** Easy
- **Реальная сложность:** ⭐⭐ (2/5) — простая, но важная
- **Частота на интервью:** ★★★ (очень часто)
- **Компании:** Практически все

**Почему это must know:**
- Это задача #1 на LeetCode и в индустрии
- Демонстрирует паттерн "HashMap для O(1) поиска"
- Базовый building block для более сложных задач
- Если не знаешь Two Sum — красный флаг для интервьюера

**Что нужно знать:**
- O(n) решение через HashMap
- Концепция "complement" (дополнения)
- Вариации: Two Sum II (sorted), 3Sum, 4Sum

---

### 2. Strings — `valid_parentheses.py`

**Выбрана: Valid Parentheses (LeetCode #20)**

- **LeetCode сложность:** Easy
- **Реальная сложность:** ⭐⭐ (2/5)
- **Частота на интервью:** ★★★ (очень часто)
- **Компании:** Amazon, Microsoft, Facebook, Bloomberg

**Почему это must know:**
- Каноническая задача на Stack
- Показывает понимание LIFO структуры
- Часто как разминка перед более сложными задачами
- В файле также: Generate Parentheses (#22) — популярный follow-up

**Что нужно знать:**
- Stack для matching скобок
- Mapping закрывающих к открывающим
- Edge cases (пустая строка, нечётная длина)

---

### 3. Stack & Queue — `sliding_window_maximum.py`

**Выбрана: Sliding Window Maximum (LeetCode #239)**

- **LeetCode сложность:** Hard
- **Реальная сложность:** ⭐⭐⭐⭐ (4/5)
- **Частота на интервью:** ★★★ (очень часто)
- **Компании:** Google, Amazon, Microsoft, Facebook

**Почему это must know:**
- Паттерн Monotonic Deque (монотонная дека) — критически важен
- O(n) вместо наивного O(n*k)
- Используется в десятках других задач
- Также в файле: Next Greater Element, Daily Temperatures

**Что нужно знать:**
- Монотонная дека (убывающая)
- Хранение индексов, не значений
- Удаление элементов с обоих концов
- Время: каждый элемент добавляется/удаляется максимум 1 раз → O(n)

---

### 4. Linked List — `reverse_list.py`

**Выбрана: Reverse Linked List (LeetCode #206)**

- **LeetCode сложность:** Easy
- **Реальная сложность:** ⭐⭐ (2/5)
- **Частота на интервью:** ★★★ (абсолютная классика)
- **Компании:** Все

**Почему это must know:**
- Если не можешь развернуть список — не пройдёшь интервью
- Building block для многих задач (palindrome, merge, reorder)
- Показывает понимание работы с указателями
- В файле также: Reverse Between, Palindrome Linked List, Reverse K-Group

**Что нужно знать:**
- Итеративный подход (3 указателя: prev, curr, next)
- Рекурсивный подход (для понимания)
- O(1) память для итеративного

---

### 5. Trees — `dfs_bfs_traversal.py` + `lowest_common_ancestor.py`

#### 5.1 DFS/BFS Traversal

- **LeetCode сложность:** Easy/Medium
- **Реальная сложность:** ⭐⭐⭐ (3/5)
- **Частота на интервью:** ★★★ (фундамент)

**Почему это must know:**
- Inorder, Preorder, Postorder — база для всех задач на деревья
- BFS (Level Order) — для задач по уровням
- Inorder для BST даёт отсортированный порядок
- В файле: Zigzag Traversal, Right Side View — популярные вариации

#### 5.2 Lowest Common Ancestor (LCA)

- **LeetCode сложность:** Medium
- **Реальная сложность:** ⭐⭐⭐ (3/5)
- **Частота на интервью:** ★★★ (топ-5 задач на деревья)
- **Компании:** Facebook, Amazon, Google, Microsoft

**Почему это must know:**
- Демонстрирует рекурсивное мышление
- Паттерн "всплытия" информации снизу вверх
- В файле также: LCA для BST, Validate BST, Kth Smallest in BST

---

### 6. Heap / Priority Queue — `kth_largest.py`

**Выбрана: Kth Largest Element (LeetCode #215)**

- **LeetCode сложность:** Medium
- **Реальная сложность:** ⭐⭐⭐ (3/5)
- **Частота на интервью:** ★★★ (классика FAANG)
- **Компании:** Facebook, Amazon, Apple, Netflix, Google

**Почему это must know:**
- Паттерн "Min-Heap размера K" — используется повсеместно
- QuickSelect — O(n) в среднем, важно знать
- В файле также: KthLargest in Stream — популярный follow-up

**Что нужно знать:**
- Min-Heap размера K для top-K задач
- QuickSelect алгоритм
- Когда что использовать (k << n vs k ≈ n)

---

### 7. Graphs — `number_of_islands.py` + `course_schedule.py`

#### 7.1 Number of Islands (LeetCode #200)

- **LeetCode сложность:** Medium
- **Реальная сложность:** ⭐⭐⭐ (3/5)
- **Частота на интервью:** ★★★ (самая частая на графы)
- **Компании:** Amazon, Google, Facebook, Microsoft

**Почему это must know:**
- #1 задача на графы для интервью
- DFS/BFS на 2D матрице — ключевой паттерн
- В файле также: Max Area, Island Perimeter, Surrounded Regions, Union-Find

#### 7.2 Course Schedule (LeetCode #207/210)

- **LeetCode сложность:** Medium
- **Реальная сложность:** ⭐⭐⭐⭐ (4/5)
- **Частота на интервью:** ★★★ (топологическая сортировка)
- **Компании:** Facebook, Amazon, Google, Uber

**Почему это must know:**
- Топологическая сортировка — фундаментальный алгоритм
- Обнаружение циклов в направленном графе
- Два подхода: DFS (Тарьян) и BFS (Кан)
- В файле также: Alien Dictionary — хитрый follow-up

---

## Порядок изучения (рекомендация)

1. **Two Sum** — начните с простого, поймите HashMap
2. **Valid Parentheses** — освойте Stack
3. **Reverse Linked List** — разберитесь с указателями
4. **DFS/BFS Traversal** — база для деревьев и графов
5. **Number of Islands** — DFS/BFS на матрице
6. **Lowest Common Ancestor** — рекурсия на деревьях
7. **Kth Largest** — Heap и QuickSelect
8. **Course Schedule** — топологическая сортировка
9. **Sliding Window Maximum** — продвинутый паттерн Monotonic Deque

---

## Что НЕ вошло в must_know (но тоже важно)

Эти файлы остались в основных папках, но их стоит изучить после must_know:

| Категория | Файл | Причина |
|-----------|------|---------|
| Arrays | sliding_window.py | Важный паттерн, но more advanced |
| Arrays | frequency_counter.py | Хороший обзор, но паттерн виден в Two Sum |
| Arrays | merge_intervals.py | Важно, но реже на интервью |
| Strings | palindrome_substring.py | DP подход сложнее |
| Strings | string_compression.py | Редко спрашивают |
| Stack | min_stack.py | Важно, но проще Sliding Window Max |
| Stack | queue_using_stacks.py | Редко спрашивают |
| Linked List | merge_sorted_lists.py | Важно, но проще reverse |
| Linked List | detect_cycle.py | Floyd's важен, но идея простая |
| Trees | max_depth.py | Слишком просто |
| Heap | top_k_elements.py | Похоже на kth_largest |
| Heap | median_from_stream.py | Hard, для продвинутых |
| Graphs | bfs_dfs.py | Базовый обзор, есть в других файлах |

---

## Как готовиться

1. **Прочитайте и поймите** каждый файл из must_know
2. **Напишите код без подглядывания** — закройте файл и напишите с нуля
3. **Объясните вслух** — представьте, что объясняете интервьюеру
4. **Изучите вариации** — в каждом файле есть follow-up задачи
5. **Практикуйтесь на LeetCode** — решите оригинальные задачи

---

*Создано для подготовки к техническим интервью. Удачи!* 🚀
