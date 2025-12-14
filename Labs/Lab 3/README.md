# Sudoku Validator

## Description

Two implementations of a Sudoku puzzle validator: a sequential version (Part 1) and a parallel version using multiprocessing (Part 2). Both validate whether a completed 9x9 Sudoku puzzle follows all the rules.

## Objectives

- Implement Sudoku validation logic
- Understand sequential vs. parallel processing
- Practice using Python's `multiprocessing` module
- Compare performance between sequential and concurrent approaches

## Files

- `Lab_3_Part1.py` - Sequential validation
- `Lab_3_Part2.py` - Parallel validation using multiprocessing

## How to Run

**Sequential Version:**
```bash
python Lab_3_Part1.py
```

**Parallel Version:**
```bash
python Lab_3_Part2.py
```

## Sudoku Rules

A valid Sudoku puzzle must satisfy:
1. Each **row** contains digits 1-9 exactly once
2. Each **column** contains digits 1-9 exactly once
3. Each 3x3 **subgrid** contains digits 1-9 exactly once

## Validation Functions

### `checkRow(puzzle, row)`
Validates a specific row of the puzzle.

### `checkColumn(puzzle, column)`
Validates a specific column of the puzzle.

### `checkSubgrid(puzzle, subgrid)`
Validates a specific 3x3 subgrid.

**Subgrid Numbering:**
```
┌───────┬───────┬───────┐
│   0   │   1   │   2   │
├───────┼───────┼───────┤
│   3   │   4   │   5   │
├───────┼───────┼───────┤
│   6   │   7   │   8   │
└───────┴───────┴───────┘
```

## Test Cases

### Test 1 (Valid Puzzle)
```python
test1 = [[6, 2, 4, 5, 3, 9, 1, 8, 7],
         [5, 1, 9, 7, 2, 8, 6, 3, 4],
         [8, 3, 7, 6, 1, 4, 2, 9, 5],
         [1, 4, 3, 8, 6, 5, 7, 2, 9],
         [9, 5, 8, 2, 4, 7, 3, 6, 1],
         [7, 6, 2, 3, 9, 1, 4, 5, 8],
         [3, 7, 1, 9, 5, 6, 8, 4, 2],
         [4, 9, 6, 1, 8, 2, 5, 7, 3],
         [2, 8, 5, 4, 7, 3, 9, 1, 6]]
```
All validations pass.

### Test 2 (Invalid - Repeated Rows)
Rows 0, 3, 6 are identical; rows 1, 4, 7 are identical; rows 2, 5, 8 are identical.

### Test 3 (Valid Puzzle)
Different valid configuration.

### Test 4 (Invalid - Subgrid Issue)
Bottom-right subgrid contains three 9's.

## Implementation Differences

### Part 1: Sequential
- Validates all rows sequentially
- Then validates all columns sequentially
- Finally validates all subgrids sequentially
- Total: 27 validation checks in sequence

### Part 2: Parallel (Multiprocessing)
- Creates 27 separate processes (9 rows + 9 columns + 9 subgrids)
- All processes run concurrently
- Main process waits for all to complete using `join()`
- Significantly faster for large-scale validation

## Performance Characteristics

| Approach | Processes | Execution Pattern |
|----------|-----------|-------------------|
| Sequential | 1 | Linear, one after another |
| Parallel | 27 | Concurrent, simultaneous execution |

## Example Output

```
Column 0 valid
Column 1 valid
Column 2 valid
...
Row 0 valid
Row 1 valid
Row 2 valid
...
Subgrid 0 valid
Subgrid 1 valid
Subgrid 2 valid
...
```

**Note:** In the parallel version, output order is non-deterministic due to concurrent execution.

## Key Concepts Demonstrated

- **Process Creation** - Using `multiprocessing.Process`
- **Process Synchronization** - Using `join()` to wait for completion
- **Parallel Algorithm Design** - Breaking problem into independent tasks
- **Data Validation** - Checking integer ranges and uniqueness

## Technical Notes

- Both versions use sets for O(1) duplicate detection
- Validation checks for:
  - Values in range [1, 9]
  - No duplicates
  - Valid integer types
- Subgrid indexing uses integer division and modulo operations
- Parallel version demonstrates speedup on multi-core systems

## Dependencies

- Python 3.x
- `multiprocessing` module (Part 2)