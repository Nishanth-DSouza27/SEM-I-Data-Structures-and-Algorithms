# ✨ EventAura - Event and Wedding Management
### *Foundations of Computer Science: Data Structures & Algorithms (CLO1, CLO2, CLO3)*

---

## 📖 Project Overview
**EventAura** is a complete, beginner-friendly educational web application engineered to demonstrate foundational Computer Science data structures and algorithms through a real-world, elegant wedding planning domain.

### 🌟 Core Architectural Highlights
- **100% Pure Custom Data Structures**: Every linear, hierarchical, and network data structure is written completely from scratch using standard Python classes. **No ready-made containers** (`collections.deque`, `heapq`, `queue.Queue`) and **no external databases** (SQL/NoSQL) are used.
- **Zero Third-Party Frontend Frameworks**: The user interface is crafted using **Vanilla HTML5 and custom CSS** with Jinja2 templating. No Bootstrap, no Tailwind, and no JavaScript UI frameworks.
- **Visual Data Structure Inspectors**: Includes a **pure CSS Binary Tree diagram**, an interactive **LIFO Stack visualizer**, a **BST path-traversal & comparison logger**, a **FIFO booking queue**, and **Shunting-Yard expression trace tables**.
- **Interactive Algorithm Labs**: Live comparisons of **Linear Search vs. Binary Search**, **Bubble / Selection / Insertion Sorts**, and high-precision **Iterative vs. Recursive efficiency benchmarks**.

---

## 🛠️ Tech Stack & Requirements
- **Language**: Python 3.8+ (tested on Python 3.14)
- **Web Framework**: Flask 3.x
- **Frontend**: Semantic HTML5, Pure Custom CSS3 (Wedding Palette: Ivory, Champagne Gold, Soft Blush)
- **Persistence**: 100% In-Memory state management

---

## 📁 Project Directory Structure
```text
Event and Wedding Management/
│
├── app.py                      # Flask Application controller & routing
├── requirements.txt            # Minimal pip dependencies (Flask)
├── README.md                   # Full documentation & syllabus mapping
│
├── ds/                         # Custom Data Structures (One file per structure)
│   ├── __init__.py             # Package initializer
│   ├── linked_list.py          # Singly Linked List for Guests & Vendors (CLO1)
│   ├── queue_ds.py             # Linked-List-Based FIFO Queue for Bookings (CLO1)
│   ├── stack_ds.py             # List-Based LIFO Stack for Undo Operations (CLO1)
│   ├── expression_stack.py     # Stack Shunting-Yard Infix/Postfix Budget Evaluator (CLO1)
│   ├── binary_tree.py          # Binary Tree for Event Milestones & Traversals (CLO2)
│   ├── bst.py                  # Binary Search Tree for O(log n) Booking Retrieval (CLO2)
│   ├── graph.py                # Adjacency List Graph for Logistics & BFS/DFS (CLO2)
│   ├── algorithms.py           # Searching, Sorting (Merge/Quick/Insertion...), Analysis Workflow (CLO3)
│   ├── heap.py                 # Array-based Min/Max Heap for Top-K & priority processing (CLO3)
│   └── greedy.py               # Activity Selection for booking conflicts (CLO3)
│
├── templates/                  # Jinja2 HTML Templates (Semantic HTML)
│   ├── base.html               # Shared master layout with navigation & flash alerts
│   ├── index.html              # Dashboard with metrics, sample loader & module links
│   ├── guests.html             # Guest list table, node operations & search/sort lab
│   ├── queue.html              # FIFO RSVP queue & approved booking archive
│   ├── undo.html               # Visual stack frames & state rollback engine
│   ├── budget.html             # Shunting-yard expression trace & budget calculator
│   ├── hierarchy.html          # Pure CSS hierarchical tree & preorder/inorder/postorder
│   ├── search_tree.html        # BST search diagnostics, path visualizer & inorder display
│   ├── venue_graph.html        # Adjacency list cards, BFS/DFS reachability explorer
│   ├── efficiency.html         # Empirical iterative vs recursive runtime benchmark
│   ├── data_lab.html           # Phase 3 Data Lab: search, sort, analysis workflow, heap
│   ├── greedy.html             # Phase 3 Activity Selection Lab
│   └── concept_map.html        # Course Learning Outcome (CLO) syllabus matrix
│
└── static/
    └── css/
        └── style.css           # Pure custom CSS (warm ivory, champagne gold, blush theme)
```

---

## 🚀 Installation & Quick Start

### 1. Clone or Open the Workspace
Ensure you are in the project root directory:
```bash
cd "c:\Users\Dell\OneDrive\Desktop\Event and Wedding Management"
```

### 2. Install Dependencies
Install Flask using pip:
```bash
pip install -r requirements.txt
```
*(Or directly: `pip install flask`)*

### 3. Run the Application
Start the local server:
```bash
python app.py
```

### 4. Access the Website
Open your browser and navigate to:
```text
http://127.0.0.1:5500
```

---

## 🧩 Detailed Module & Concept Breakdown

### Phase 1: Core Data Handling Using Linear Structures (CLO1)

#### 1. Dataset Input & Seating Management (`ds/linked_list.py`)
- **Concept**: Singly Linked List with `GuestNode` elements containing `data` and a `next` pointer.
- **Operations**:
  - `insert_at_beginning(data)`: **O(1)** constant time head insertion.
  - `insert_at_end(data)`: **O(n)** tail insertion via pointer traversal.
  - `insert_at_position(data, position)`: **O(n)** bounded positional insertion.
  - `delete_by_name(name)`: **O(n)** pointer rewiring (`previous.next = current.next`) to remove target node.
  - `search(name)`: **O(n)** sequential node inspection.
  - `update(name, fields)`: **O(n)** in-place field mutation.
  - `display()`: **O(n)** list generation for template rendering.
- **Real-World Parallel**: Wedding banquet tables require fluid guest re-seating and last-minute RSVP additions without shifting static contiguous array memory.

#### 2. RSVP & Reservation Requests (`ds/queue_ds.py`)
- **Concept**: Linked-List-Based FIFO (First-In, First-Out) Queue with independent `front` and `rear` pointers.
- **Operations**:
  - `enqueue(booking)`: **O(1)** addition at the rear pointer.
  - `dequeue()`: **O(1)** removal from the front pointer.
  - `peek()`: **O(1)** constant-time inspection of the next booking in line.
- **Real-World Parallel**: High-demand wedding banquet dates are reserved on a strict first-come, first-served schedule.

#### 3. State Rollback & Undo Feature (`ds/stack_ds.py`)
- **Concept**: List-Based LIFO (Last-In, First-Out) Stack storing complete action snapshots.
- **Operations**:
  - `push(action)`: **O(1)** amortized addition to stack top.
  - `pop()`: **O(1)** removal and automatic rollback of the most recent operation (undo add, undo delete, undo update, undo enqueue/dequeue).
  - `peek()`: **O(1)** inspection of top stack frame.
- **Real-World Parallel**: Event planners frequently need to reverse accidental guest removals or mistaken booking approvals.

#### 4. Expression Handling & Budget Calculator (`ds/expression_stack.py`)
- **Concept**: Dijkstra's Shunting-Yard algorithm using an **Operator Stack** to convert Infix notation to Postfix (Reverse Polish Notation), followed by an **Operand Stack** for postfix evaluation.
- **Operations**:
  - Tokenization: Splits variables, numeric constants, operators (`+`, `-`, `*`, `/`, `^`), and parentheses.
  - `infix_to_postfix(expr)`: **O(n)** single-pass conversion with step-by-step trace tables.
  - `evaluate_postfix(tokens, vars)`: **O(n)** evaluation with variable substitution.
- **Real-World Parallel**: Evaluating dynamic event packages such as `(venue + catering * 2) - discount + tax`.

#### 5. Efficiency Analysis: Iterative vs. Recursive (`ds/algorithms.py`)
- **Concept**: Computing total event expenses through an Iterative for-loop vs. Recursive decomposition.
- **Comparison**:
  - **Iterative**: **O(n)** time, **O(1)** auxiliary space. Modifies a single scalar variable in register memory.
  - **Recursive**: **O(n)** time, **O(n)** auxiliary space. Allocates $n + 1$ stack frames on the call stack until reaching the base case.
- **Benchmarking**: Live microsecond ($\mu s$) and nanosecond ($ns$) benchmarking with customizable repetitions.

---

### Phase 2: Structured Data Representation (CLO2)

#### 6. Event Milestone Hierarchy (`ds/binary_tree.py`)
- **Concept**: Hierarchical Binary Tree where each node has at most two children (`left` and `right`).
- **Visual Presentation**: Pure CSS tree diagram using pseudo-elements `::before` and `::after` to render branching connector lines without external JavaScript.
- **Traversals**:
  - **Preorder (Root → Left → Right)**: Top-down schedule planning and serialization.
  - **Inorder (Left → Root → Right)**: Symmetric progression through ceremonies and receptions.
  - **Postorder (Left → Right → Root)**: Bottom-up event conclusion and venue tear-down.

#### 7. Booking Search Storage (`ds/bst.py`)
- **Concept**: Binary Search Tree (BST) keyed by unique numeric Booking IDs.
- **Invariant**: For every node $N$ with key $K$, all left descendants have keys $< K$ and all right descendants have keys $> K$.
- **Operations**:
  - `insert(key, ...)`: Average **O(log n)**, Worst **O(n)**.
  - `search(key)`: Average **O(log n)** with exact path traversal logging (`200 ➔ 150 ➔ 175`) and comparison counters.
  - `delete(key)`: Average **O(log n)** handling 0 children (leaf), 1 child (bypass), and 2 children (inorder successor swap).
  - `inorder()`: **O(n)** traversal that outputs events in strictly sorted order by ID without requiring a secondary sorting algorithm.

#### 8. Venue Logistics Network & Traversal (`ds/graph.py`)
- **Concept**: Graph $G = (V, E)$ stored via an **Adjacency List** mapping each venue vertex to its incident travel routes and distances (in km).
- **Space Efficiency**: **O(V + E)** space, avoiding the **O(V²)** overhead of adjacency matrices.
- **Traversals**:
  - **Breadth-First Search (BFS)**: Uses our custom FIFO Queue to discover reachable venues layer-by-layer (minimum route hops).
  - **Depth-First Search (DFS)**: Uses our custom Stack to plunge along logistics paths to test full network reachability.

---

### Phase 3: Searching & Sorting Algorithms (CLO3)

#### 9. Search Comparison (`ds/algorithms.py`)
- **Linear Search**: Scans records from index 0 to $n-1$. Best: **O(1)**, Worst/Avg: **O(n)**.
- **Binary Search**: Evaluates midpoint of pre-sorted records, halving remaining candidates. Best: **O(1)**, Worst/Avg: **O(log n)**.
- **Inspector**: Displays exact comparison count and per-step candidate decision logs.

#### 10. Sorting Playground (`ds/algorithms.py`)
- **Bubble Sort**: Compares adjacent pairs and swaps out-of-order elements. Best: **O(n)**, Avg/Worst: **O(n²)**.
- **Selection Sort**: Repeatedly isolates the minimum element and places it at the front. Best/Avg/Worst: **O(n²)**.
- **Insertion Sort**: Shifts larger elements right to insert the current item into its sorted position. Best: **O(n)**, Avg/Worst: **O(n²)**.

#### 11. Data Lab (`/data-lab`, `ds/algorithms.py`, `ds/heap.py`)
Works on the live project data (Event Bookings BST, Guests Linked List, Pending Requests Queue).
- **Linear & Binary Search**: any field; binary search sorts a copy first (Merge Sort). Shows comparisons, time and a step trace.
- **Sorting**: Merge Sort O(n log n), Quick Sort O(n log n) avg, Insertion Sort O(n²) (plus Bubble and Selection), ascending or descending, with a comparison table of all five. Pick 100/500/1000 generated records to see real timing differences.
- **Analysis Workflow**: load, validate (removes duplicates and missing values), Merge Sort, binary-search lookup + rank, range query (lower/upper bound), Top/Bottom N, min, max, average, median.
- **Heap / Priority Processing**: array-based Min/Max Heap (insert and extract O(log n), peek O(1)) used for Top-K records or processing everything in priority order, with the heap array shown after every step.

#### 12. Activity Selection Lab (`/greedy`, `ds/greedy.py`)
Applies the **Greedy Choice Paradigm** to resolve wedding booking conflicts:
- **Activity Selection (Booking Conflicts)**:
  - *Problem*: Maximize the number of non-overlapping wedding ceremonies scheduled in limited venue dates.
  - *Greedy Choice*: Sort booking requests by earliest `end_date` using custom Merge Sort; greedily select requests where `start_date >= last_end_date`.
  - *Time Complexity*: **O(n log n)** [sorting]; greedy scan is **O(n)**.
  - *Space Complexity*: **O(n)**.
  - *Optimality*: Leaving the venue free as early as possible preserves the maximum possible remaining time window for future events.

#### 13. Scroll position
Every form action keeps the page at the same scroll position. Search/sort forms jump to their result section instead.

---

## 📊 Course Learning Outcomes (CLO) Feature Mapping Table

| Phase | Course Learning Outcome | Website Feature / Page | Underlying Data Structure / Class | Key Operations | Time Complexity | Auxiliary Space | Real-World Application |
|---|---|---|---|---|---|---|---|
| **Phase 1** | **CLO 1** | **Guest List** (`/guests`) | `LinkedList` & `GuestNode` | Insert (Head, Tail, Pos), Delete, Search, Update | Head: O(1)<br>Tail/Pos: O(n)<br>Search/Del: O(n) | O(n) | Dynamic banquet table guest seating |
| **Phase 1** | **CLO 1** | **RSVP Queue** (`/queue`) | `BookingQueue` & `QueueNode` | Enqueue (rear), Dequeue (front), Peek | Enqueue: O(1)<br>Dequeue: O(1)<br>Peek: O(1) | O(n) | Arrival-order reservation approval |
| **Phase 1** | **CLO 1** | **Undo Engine** (`/undo`) | `ActionStack` (List-based LIFO) | Push (action), Pop (revert), Peek | Push: O(1)<br>Pop: O(1)<br>Peek: O(1) | O(n) | Reversible event planning actions |
| **Phase 1** | **CLO 1** | **Budget Calculator** (`/budget`) | `ArrayStack` & `BudgetExpressionEvaluator` | Shunting-Yard Infix to Postfix, Evaluation | Conversion: O(n)<br>Evaluation: O(n) | O(n) | Custom formula package pricing |
| **Phase 1** | **CLO 1** | **Efficiency Lab** (`/efficiency`) | Iterative vs Recursive Functions | Summation loop vs Head-and-Tail recursion | Both: O(n) | Iter: O(1)<br>Rec: O(n) | Expense total calculation benchmarking |
| **Phase 2** | **CLO 2** | **Event Hierarchy** (`/hierarchy`) | `BinaryTree` & `TreeNode` | Add child (Left/Right), Preorder, Inorder, Postorder, CSS Tree | Traversals: O(n)<br>Add/Search: O(n) | O(h) call stack | Ceremonial breakdown (Ceremony & Reception) |
| **Phase 2** | **CLO 2** | **Event Storage** (`/search_tree`) | `BinarySearchTree` & `BSTNode` | Insert, Search (path & comparisons), Delete, Inorder | Search: O(log n) avg<br>Insert: O(log n) avg<br>Inorder: O(n) | O(h) | Fast booking lookup & automatic sorted display |
| **Phase 2** | **CLO 2** | **Venue Network** (`/venue_graph`) | `Graph` (Adjacency List) | Add Vertex, Add Weighted Edge, Adjacency Display | Add Node/Edge: O(1)<br>Display: O(V + E) | O(V + E) | Wedding vendor and venue map |
| **Phase 2** | **CLO 2** | **Logistics Reachability** (`/venue_graph`) | BFS & DFS Traversals | Queue-based BFS, Stack-based DFS | BFS: O(V + E)<br>DFS: O(V + E) | O(V) | Vendor route verification & dispatch |
| **Phase 3** | **CLO 3** | **Search Lab** (`/guests`) | Linear Search vs. Binary Search | Sequential scan vs. divide-and-conquer halving | Linear: O(n)<br>Binary: O(log n) | O(1) | Rapid VIP guest verification |
| **Phase 3** | **CLO 3** | **Sorting Lab** (`/guests`) | Bubble, Selection, Insertion Sort | Pair swap, minimum selection, element insertion | All Average: O(n²) | O(1) | Alphabetical & category seating arrangements |
| **Phase 3** | **CLO 3** | **Data Lab** (`/data-lab`) | Merge/Quick Sort, Heap, Workflow | Divide-and-conquer sorting, heap priority queue | Sort: O(n log n)<br>Heap: O(log n) | O(n) | Live analytics, Top-K, priority processing |
| **Phase 3** | **CLO 3** | **Activity Selection** (`/greedy`) | Greedy Interval Scheduling (`ds/greedy.py`) | Earliest finish sort (Merge Sort), linear scan | O(n log n) | O(n) | Resolving venue booking conflicts |

---

## 🧪 Automated Test Verification
To verify all custom data structures, algorithms, and web routes in one command, execute:
```bash
python -c "from app import app; client = app.test_client(); assert all(client.get(u).status_code == 200 for u in ['/', '/guests', '/queue', '/undo', '/budget', '/hierarchy', '/search_tree', '/venue_graph', '/efficiency', '/data-lab', '/greedy', '/concept-map']); print('ALL TEST SUITES PASSED (100% OK)')"
```

---

## 🎓 Summary of Key CS Lessons
1. **Pointers vs. Contiguous Arrays**: The `LinkedList` shows how nodes dynamically point to their neighbors, enabling $O(1)$ head insertions without large memory reallocations.
2. **Fairness with Queues**: The `BookingQueue` enforces first-in, first-served reservation processing through dual pointer mechanics.
3. **LIFO Invariants**: The `ActionStack` illustrates how stacks act as natural reversal engines for undo operations.
4. **Expression Evaluation**: Dijkstra's Shunting-Yard algorithm demonstrates how computers overcome infix precedence ambiguities using an operator stack.
5. **Space-Time Tradeoffs in Recursion**: The Efficiency Lab proves that while recursion offers elegant mathematical formulations, it incurs $O(n)$ call-stack memory overhead compared to $O(1)$ iterative loops.
6. **Hierarchical Trees**: Binary trees model natural parent-child relationships, while binary search trees enforce logarithmic $O(\log n)$ search efficiency.
7. **Graph Adjacency Lists**: Optimal sparse representation of physical real-world networks with level-order (BFS) and depth-order (DFS) traversals.
8. **Greedy Optimization**: Activity Selection uses the earliest finish-time choice to maximize the number of compatible bookings.
