## 01 Supermarket queue management

### Mistake 1
Forgot to validate negative indices in insert().

### Mistake 2
Forgot to validate the upper index boundary in pop().

### Lessons learned
- Insert accepts indices from 0 to len(list).
- Pop accepts indices from 0 to len(list) - 1.
- Validate both lower and upper boundaries.
- Passing given test cases does not guarantee
  that a program is free from logical errors.
- Always test boundary conditions independently.

## 02: Index and Slice Report

### Mistakes
1. Accessed the sliced list instead of the original list.
2. Validated the index against the wrong list length.
3. Used > instead of >= for index validation.
4. Assumed an empty slice means the individual index is valid.
5. Repeated the same print statement in multiple conditions.
6. Introduced unnecessary conditional blocks.

### Lessons learned
- Identify independent responsibilities before coding.
- A sliced list has its own indices.
- Indexing requires boundary validation.
- Slicing handles out-of-range boundaries automatically.
- Avoid unnecessary conditions.
- Keep common statements outside conditional blocks.
- Think about unexpected inputs before completing a program.

## 03: Even and Odd Separation

Status: Completed independently
Original test cases: 5/5
Additional test cases: 7/7
Logical mistakes: None

Concepts practised:
- List traversal
- Modulo operator
- Conditional statements
- List append operation
- Preserving original list and order

Time complexity: O(n)
Space complexity: O(n)

## 04 – Find All Matching Positions

### Mistakes
- Misunderstood zero-based indexing as the target having to appear at index 0.
- Confused the number of occurrences with index positions.
- Used index() despite the coding restrictions.
- Initial logic could not handle more than two matching elements.
- Used unnecessary else: pass statements.
- Declared an unused variable (index_num).

### What I implemented
- Found all matching indices using range() and len().
- Implemented an alternative solution using enumerate().
- Handled duplicate values, empty lists and absent targets.
- Preserved ascending index order without sorting.
- Removed unnecessary statements and variables.

## 05 – Reverse Manually

### Mistakes
- No mistakes.

## What I implemented
- Traversed the list backwards using range() with a negative step.
- Used len(numbers) - 1 to access the last valid index.
- Created a new reversed list using append().
- Preserved the original list, duplicates and negative values.
- Handled empty lists without additional conditions.
- Followed all coding restrictions.

## 06: Manual List Statistics

### Mistakes
1. Used comma-separated input instead of space-separated input.
2. Accessed numbers[0] before validating the empty list.
3. Calculated average outside the valid-input block.
4. Used round() instead of fixed decimal formatting.

### Lessons learned
- Validate input before accessing or processing it.
- Understand the order in which Python executes statements.
- Prevent division by zero before performing division.
- Rounding and output formatting are different.
- Initialize minimum and maximum using the first element
  of a validated nonempty list.

### Complexity
Time: O(n)
Auxiliary space: O(1)
Algorithm: Asymptotically optimal.