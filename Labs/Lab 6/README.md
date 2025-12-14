# Dining Philosophers Problem

## Description

Three different solutions to the classic Dining Philosophers synchronization problem using multiprocessing. Each solution demonstrates a different deadlock prevention strategy.

## Objectives

- Understand and prevent deadlock conditions
- Implement multiple deadlock prevention strategies
- Use process synchronization with semaphores
- Practice concurrent programming with multiprocessing

## Files

- `Lab_6_Part1.py` - **Limiting Strategy** (max 4 philosophers eating simultaneously)
- `Lab_6_Part2.py` - **Lock Strategy** (atomic chopstick acquisition)
- `Lab_6_Part3.py` - **Ordering Strategy** (asymmetric resource ordering)

## The Problem

Five philosophers sit around a circular table:
- Each philosopher alternates between **thinking** and **eating**
- There are 5 chopsticks (one between each pair of philosophers)
- A philosopher needs **both adjacent chopsticks** to eat
- Deadlock can occur if all philosophers pick up their left chopstick simultaneously

```
        Philosopher 0
       /             \
  Chopstick 4     Chopstick 0
     /                 \
Philosopher 4      Philosopher 1
    |                   |
Chopstick 3         Chopstick 1
     \                 /
  Philosopher 3   Philosopher 2
       \             /
        Chopstick 2
```

## Deadlock Conditions

Deadlock occurs when all four conditions are met:
1. **Mutual Exclusion**: Chopsticks can't be shared
2. **Hold and Wait**: Philosophers hold one chopstick while waiting for another
3. **No Preemption**: Chopsticks can't be forcibly taken
4. **Circular Wait**: Each philosopher waits for the next one's chopstick

## Solutions

### Part 1: Limiting Strategy

**Approach:** Limit the number of philosophers that can eat simultaneously.

**Implementation:**
```python
limiter = multiprocessing.Semaphore(4)  # Max 4 can attempt to eat
```

**How It Works:**
- Only 4 out of 5 philosophers can pick up chopsticks at once
- The 5th philosopher must wait
- Breaking circular wait by reducing concurrent resource users

**Advantages:**
- Simple to implement
- Guarantees deadlock freedom
- Fair resource distribution

**Disadvantages:**
- Reduces concurrency (only 4 can try to eat)
- One philosopher always waiting

### Part 2: Lock Strategy

**Approach:** Acquire both chopsticks atomically or none at all.

**Implementation:**
```python
with chopstickLock:
    if chopstick[left].acquire(block=False):
        if chopstick[right].acquire(block=False):
            # Both acquired, eat
        else:
            chopstick[left].release()  # Release left
```

**How It Works:**
- Use a global lock to ensure atomic chopstick acquisition
- Try to acquire both chopsticks without blocking
- If both succeed: eat
- If only one succeeds: release it and try again later

**Advantages:**
- Prevents partial acquisition
- No philosopher holds one chopstick indefinitely
- All-or-nothing approach

**Disadvantages:**
- More complex logic
- Global lock serializes acquisition attempts

### Part 3: Ordering Strategy

**Approach:** Impose asymmetric resource ordering.

**Implementation:**
```python
if id % 2 == 1:  # Odd philosophers
    acquire(left)
    acquire(right)
else:            # Even philosophers
    acquire(right)
    acquire(left)
```

**How It Works:**
- Odd-numbered philosophers acquire left then right
- Even-numbered philosophers acquire right then left
- Breaks circular wait condition
- At least one philosopher can always acquire both

**Advantages:**
- Simple and elegant
- No global lock needed
- Full concurrency possible
- Well-established solution

**Disadvantages:**
- Requires asymmetric protocol

## Execution Flow

### Each Philosopher (6 iterations):

1. **Think** for a random time (100-300ms)
2. **Acquire** left and right chopsticks (strategy-dependent)
3. **Eat** for a random time (100-300ms)
4. **Release** both chopsticks
5. **Repeat**

## Example Output

```
DEBUG: philosopher0 thinking
DEBUG: philosopher0 has chopstick0
DEBUG: philosopher0 has chopstick1
DEBUG: philosopher0 eating
DEBUG: philosopher0 is to release chopstick1
DEBUG: philosopher0 is to release chopstick0
DEBUG: philosopher1 thinking
...
```

**Note:** Output order is non-deterministic due to concurrent execution.

## Deadlock Analysis

| Solution | Deadlock Prevention Method | Condition Broken |
|----------|---------------------------|------------------|
| Part 1 | Limit concurrent access | Circular Wait |
| Part 2 | All-or-nothing acquisition | Hold and Wait |
| Part 3 | Asymmetric ordering | Circular Wait |

## Configuration

```python
numberOfPhilosophers = 5
iterations = 6  # Each philosopher eats 6 times
```

## Key Concepts Demonstrated

- **Deadlock Prevention**: Multiple strategies
- **Process Synchronization**: Using semaphores
- **Critical Sections**: Chopstick acquisition/release
- **Resource Allocation**: Managing shared resources
- **Concurrent Algorithm Design**: Different approaches to same problem

## Performance Comparison

| Strategy | Max Concurrent Eaters | Complexity | Fairness |
|----------|----------------------|------------|----------|
| Limiting | 4 | Low | High |
| Lock | 5 | Medium | Medium |
| Ordering | 5 | Low | High |

## Technical Notes

- Uses `multiprocessing` for true parallelism
- Each philosopher is a separate process
- Chopsticks represented as semaphores (initial value = 1)
- Random delays simulate thinking/eating times
- `join()` ensures all processes complete before exit

## Common Pitfalls Avoided

1. **Deadlock**: All solutions prevent circular wait
2. **Starvation**: Fair semaphore implementation prevents starvation
3. **Race Conditions**: Proper semaphore usage ensures mutual exclusion

## Dependencies

- Python 3.x
- `multiprocessing` module (standard library)
- `random` module (standard library)
- `time` module (standard library)