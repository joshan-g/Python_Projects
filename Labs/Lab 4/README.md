# Multithreaded Merge Sort

## Description

A parallel implementation of the merge sort algorithm using Python's threading module. The program splits a list into two halves, sorts them concurrently in separate threads, and then merges the results in a third thread.

## Objectives

- Implement concurrent sorting using threads
- Understand thread creation and synchronization
- Practice merge sort algorithm
- Work with shared variables between threads

## How to Run

```bash
python Lab_4.py
```

## Algorithm Overview

The program uses a three-thread approach:

```
Thread 1: Sort first half  ─┐
                            ├─→ Thread 3: Merge both halves
Thread 2: Sort second half ─┘
```

### Execution Flow

1. **Thread 1** sorts the first half of the list
2. **Thread 2** sorts the second half of the list (runs concurrently with Thread 1)
3. Main thread waits for both sorting threads to complete
4. **Thread 3** merges the two sorted halves
5. Main thread waits for merge to complete
6. Final sorted list is displayed

## Implementation Details

### Shared Variables

```python
testcase = [80, 5, 7, 7, -4, 1, 3, 4]  # Input list
sortedFirstHalf = []                     # Output from Thread 1
sortedSecondHalf = []                    # Output from Thread 2
SortedFullList = []                      # Final merged result
```

### Functions

#### `sortingWorker(firstHalf: bool)`
Sorts either the first or second half of the list.

**Parameters:**
- `firstHalf`: If `True`, sorts first half; if `False`, sorts second half

**Algorithm Used:** Bubble Sort
- Simple to implement
- Efficient for small lists
- In-place sorting with O(n²) complexity

**Process:**
1. Extract appropriate half of the list
2. Apply bubble sort algorithm
3. Store result in corresponding shared variable

#### `mergingWorker()`
Merges two sorted halves into a single sorted list.

**Algorithm:**
- Two-pointer technique
- Compares elements from both halves
- Builds final sorted list
- Appends remaining elements

## Example Execution

**Input:**
```python
testcase = [80, 5, 7, 7, -4, 1, 3, 4]
```

**After Thread 1 (first half):**
```python
sortedFirstHalf = [-4, 5, 7, 80]
```

**After Thread 2 (second half):**
```python
sortedSecondHalf = [1, 3, 4, 7]
```

**After Thread 3 (merge):**
```python
SortedFullList = [-4, 1, 3, 4, 5, 7, 7, 80]
```

**Output:**
```
The final sorted list is  [-4, 1, 3, 4, 5, 7, 7, 80]
```

## Thread Synchronization

### Thread Creation
```python
thread1 = threading.Thread(target=sortingWorker, args=(True,))
thread2 = threading.Thread(target=sortingWorker, args=(False,))
```

### Synchronization with join()
```python
thread1.start()
thread2.start()
thread1.join()  # Wait for thread1 to complete
thread2.join()  # Wait for thread2 to complete
```

The `join()` method ensures the main thread waits for child threads to complete before proceeding.

## Performance Characteristics

| Phase | Threads | Time Complexity |
|-------|---------|-----------------|
| Sorting (each half) | 2 concurrent | O(n²/4) each |
| Merging | 1 | O(n) |
| Overall | 3 total | O(n²) worst case |

**Benefits of Threading:**
- On multi-core systems, both halves sort simultaneously
- Reduces wall-clock time compared to sequential sorting
- Demonstrates parallel algorithm design

## Key Concepts Demonstrated

- **Thread Creation** - Using `threading.Thread`
- **Thread Synchronization** - Using `join()` for coordination
- **Shared Memory** - Multiple threads accessing common variables
- **Parallel Algorithms** - Divide-and-conquer with concurrency
- **Merge Algorithm** - Combining sorted sequences

## Technical Notes

- Uses Python's threading module (shared memory model)
- Suitable for CPU-bound tasks on multi-core processors
- Bubble sort chosen for simplicity (can be replaced with quicksort/mergesort)
- List slicing used to divide the original list
- In-place modification of shared lists using `[:]` notation

## Limitations

- Python's GIL (Global Interpreter Lock) may limit true parallelism
- Better suited for I/O-bound tasks in Python
- For CPU-intensive sorting, `multiprocessing` might be more effective

## Dependencies

- Python 3.x
- `threading` module (standard library)