# Homework 2: Optimization Algorithms

## Task 1: Min/Max Search (Divide and Conquer)
An efficient algorithm for finding the minimum and maximum elements with ~1.5n comparisons has been implemented (24% better than simple enumeration).

**Additionally:**
- Comparison counter for efficiency analysis
- Tests for arrays of different sizes (10, 100, 1000 elements)
- Handling of extreme cases

## Task 2: 3D printer queue optimization (Greedy algorithm)
The algorithm optimizes the print queue taking into account the priorities of tasks and the technical limitations of the printer.

**Criteria met:**
-  Grouping models for parallel printing
-  Prioritizing tasks (thesis → laboratory → personal)
-  Time calculation (max time in a group)
-  Using dataclass

**Additionally:**
- PrintBatch class for working with groups
- 3 additional test scenarios

## Run:
```bash
python part1.py
python part2.py
```

## Conclusion
Two algorithmic approaches have been implemented: "divide and conquer" for efficient search and a greedy algorithm for optimization with constraints. All mandatory criteria are met, the code is structured using dataclass