# Producer-Consumer Problem

## Description

A classic synchronization problem implementation using threads, semaphores, and a circular buffer. One thread produces items while another consumes them, with proper synchronization to prevent race conditions.

## Objectives

- Implement the producer-consumer synchronization pattern
- Use semaphores for thread coordination
- Work with mutex locks for critical sections
- Understand circular buffer data structure
- Handle bounded buffer scenarios

## How to Run

```bash
python Lab_5.py
```

## Problem Description

The **Producer-Consumer Problem** involves:
- A **producer** thread that generates items and places them in a shared buffer
- A **consumer** thread that removes and processes items from the buffer
- A **bounded buffer** with limited capacity
- Need for synchronization to prevent:
  - Producer from adding to a full buffer
  - Consumer from removing from an empty buffer
  - Race conditions on buffer access

## Implementation Components

### Circular Buffer

```python
class circularBuffer:
    - _buffer: list of fixed size
    - _in_index: position for next insert
    - _out_index: position for next remove
    
    Methods:
    - insert(item): Add item to buffer
    - remove(): Remove and return item from buffer
```

**Advantages:**
- Efficient use of fixed-size array
- O(1) insert and remove operations
- No need to shift elements

### Synchronization Primitives

#### Semaphores
```python
full = threading.Semaphore(0)      # Counts full buffer slots
empty = threading.Semaphore(SIZE)  # Counts empty buffer slots
```

#### Mutex Lock
```python
mutex = threading.Lock()  # Protects critical sections
```

### Producer Thread

```python
def producer():
    for _ in range(SIZE * 2):
        item = waitForItemToBeProduced()  # Simulate production
        empty.acquire()      # Wait for empty slot
        mutex.acquire()      # Enter critical section
        buffer.insert(item)  # Add to buffer
        mutex.release()      # Leave critical section
        full.release()       # Signal item available
```

### Consumer Thread

```python
def consumer():
    for _ in range(SIZE * 2):
        full.acquire()             # Wait for item
        mutex.acquire()            # Enter critical section
        item = buffer.remove()     # Remove from buffer
        mutex.release()            # Leave critical section
        empty.release()            # Signal slot empty
        waitForItemToBeConsumed(item)  # Simulate consumption
```

## Synchronization Protocol

### Producer Protocol
1. **Wait for space** - `empty.acquire()`
2. **Lock buffer** - `mutex.acquire()`
3. **Insert item** - `buffer.insert(item)`
4. **Unlock buffer** - `mutex.release()`
5. **Signal fullness** - `full.release()`

### Consumer Protocol
1. **Wait for item** - `full.acquire()`
2. **Lock buffer** - `mutex.acquire()`
3. **Remove item** - `buffer.remove()`
4. **Unlock buffer** - `mutex.release()`
5. **Signal emptiness** - `empty.release()`

## Example Output

```
DEBUG: 42 produced
DEBUG: 17 produced
DEBUG: 42 consumed
DEBUG: 89 produced
DEBUG: 17 consumed
DEBUG: 23 produced
DEBUG: 89 consumed
...
```

**Note:** Output order varies due to random delays and thread scheduling.

## Configuration

```python
SIZE = 5  # Buffer capacity
```

The program produces and consumes `SIZE * 2` items (10 items total with default size).

## Timing and Randomness

Both producer and consumer simulate work with random delays:
- Production time: 100-300 ms (random)
- Consumption time: 100-300 ms (random)

This creates realistic scenarios where producer might run faster or slower than consumer.

## Key Concepts Demonstrated

### Critical Section Protection
The mutex ensures only one thread accesses the buffer at a time.

### Condition Synchronization
Semaphores ensure:
- Producer doesn't overflow the buffer
- Consumer doesn't underflow the buffer

### Deadlock Avoidance
Proper ordering of semaphore operations prevents deadlock.

## Synchronization Analysis

### Why This Works

1. **Mutual Exclusion**: Mutex prevents simultaneous buffer access
2. **Bounded Buffer**: `empty` semaphore prevents overflow
3. **Availability**: `full` semaphore prevents underflow
4. **No Deadlock**: Semaphores acquired in consistent order

### What Could Go Wrong Without Synchronization?

| Issue | Without Semaphores | Without Mutex |
|-------|-------------------|---------------|
| Overflow | Producer overwrites data | N/A |
| Underflow | Consumer reads invalid data | N/A |
| Race Condition | N/A | Corrupted buffer indices |
| Lost Updates | N/A | Concurrent modifications |

## Performance Considerations

- **Buffer Size**: Larger buffers reduce blocking frequency
- **Production/Consumption Rate**: Unbalanced rates lead to frequent blocking
- **Random Delays**: Simulate real-world variable processing times

## Technical Notes

- Uses Python's `threading` module
- Semaphore operations are atomic
- `acquire()` blocks if count is zero
- `release()` increments count and wakes waiting threads
- Mutex implemented as binary semaphore (lock)

## Dependencies

- Python 3.x
- `threading` module (standard library)
- `random` module (standard library)
- `time` module (standard library)