# Advent of Code 2026 🎄

**12 Days. 24 Puzzles. Quite a Bit of Python. And Plenty of Debugging.**

This repository contains my Python solutions for **Advent of Code 2026**.

Twelve days of programming challenges, each bringing a different problem to understand and work through. Some involved straightforward logic, while others required a deeper look into algorithms, mathematics, and optimization.

It was a good opportunity to explore different problem-solving techniques, understand how they work, and learn when to apply them.

The repository includes the Python solutions, corresponding input files, and a screenshot of the Day 12 Part 2 completion.

![Advent of Code 2026!](day%2012/day12_part2.png)

## 📁 Repository Structure

```text
advent-of-code-2026/
│
├── day 1/
│   ├── day1_code_part1.py
│   ├── day1_code_part2.py
│   └── day1_input.txt
│
├── day 2/
│   ├── day2_code_part1.py
│   ├── day2_code_part2.py
│   └── day2_input.txt
│
├── ...
│
├── day 12/
│   ├── day12_code_part1.py
│   ├── day12_input.txt
│   └── day12_part2.png
│
└── README.md
```

Each day has its own folder containing the solution scripts and input file, making it easier to navigate and explore individual challenges.

## 🧩 Challenges & Approaches

A brief look at the problems and the techniques used to solve them.

| Day | Challenge | Approach |
|---|---|---|
| 01 | Frequency Analysis | Python Counter, sorting and arithmetic |
| 02 | Cyclic Sequences | Modular arithmetic and greedy selection |
| 03 | Geometric Patterns | Bit manipulation, coordinate geometry and combinatorics |
| 04 | Pattern Matching | String processing and constraint checking |
| 05 | Button Operations | Simulation, state-space exploration and BFS |
| 06 | Grid Reconstruction | Graph traversal, BFS and geometric transformations |
| 07 | Coordinate Relationships | Dependency resolution and symbolic mathematics using SymPy |
| 08 | Sequence Generation | Mathematical indexing and triangular numbers |
| 09 | Pipe Configurations | Bitmasks, constraint propagation and SAT solving |
| 10 | Robot Navigation | BFS, Hungarian algorithm and A* search |
| 11 | Conditional Arithmetic | Reverse processing and interval arithmetic |
| 12 | Recursive Mazes | BFS, Dijkstra's algorithm, recursion and memoization |

### A Few Notable Challenges

**Day 5 – State-Space Exploration**

Explored how different button operations could produce reachable numerical states, using BFS to systematically search through possibilities.

**Day 8 – Mathematical Optimization**

Rather than generating an extremely large sequence, used triangular numbers and integer square roots to identify the required positions directly.

**Day 9 – Constraint Solving**

Worked with bitmasks and constraint propagation before approaching the second part as a Boolean satisfiability problem using PySAT and the Glucose4 solver.

**Day 10 – Pathfinding and Optimization**

Combined BFS with the Hungarian algorithm for assignment optimization, followed by A* search for coordinated robot movement.

**Day 12 – Recursive Maze Solving**

Worked with hierarchical mazes, combining BFS, Dijkstra's algorithm and recursion to calculate paths across different levels.



## 🛠️ Technologies & Concepts

**Language:** Python

**Libraries:**
- `collections`
- `heapq`
- `itertools`
- `math`
- `re`
- `pathlib`
- `SymPy`
- `PySAT`

**Concepts explored:**
- Data structures and frequency analysis
- Modular arithmetic and bit manipulation
- Graphs, BFS and shortest-path algorithms
- Greedy algorithms and state-space exploration
- A* search and assignment optimization
- Constraint propagation and SAT solving
- Linear algebra and symbolic computation
- Recursion, memoization and interval processing

## 🎄 Final Thoughts

Completing Advent of Code 2026 was a challenging but rewarding experience.

What made it worthwhile was getting to understand different approaches to problem-solving, working through unfamiliar algorithms, and learning how to break down problems that initially seemed complicated.

Not every solution was straightforward, and not every first approach was the most efficient. But understanding the process behind each problem was just as valuable as reaching the final answer.

**12 days, 24 puzzles, and a considerably better appreciation for problem-solving.**

A good challenge, a lot of learning, and more than enough reasons to appreciate a well-placed `print()` statement.