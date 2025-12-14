# Operating Systems Projects

## Overview

This repository contains all projects for Operating Systems. The projects progressively explore fundamental operating systems concepts including process management, concurrency, synchronization, and parallel programming.

## Repository Structure

```
├── Labs/
│   ├── Lab 1/          # 2048 Game Implementation
│   ├── Lab 2/          # Rational Numbers Calculator
│   ├── Lab 3/          # Sudoku Validator (Sequential & Parallel)
│   ├── Lab 4/          # Multithreaded Merge Sort
│   ├── Lab 5/          # Producer-Consumer Problem
│   └── Lab 6/          # Dining Philosophers Problem
├── README.md
└── .gitignore
```

## Lab Summary

| Lab | Topic | Key Concepts |
|-----|-------|--------------|
| Lab 1 | 2048 Game | Python fundamentals, game logic, 2D arrays |
| Lab 2 | Rational Numbers | Object-oriented programming, GUI with Tkinter |
| Lab 3 | Sudoku Validator | Multiprocessing, parallel validation |
| Lab 4 | Merge Sort | Threading, concurrent sorting algorithms |
| Lab 5 | Producer-Consumer | Semaphores, mutex locks, circular buffers |
| Lab 6 | Dining Philosophers | Deadlock prevention, synchronization strategies |

## Technologies Used

- **Language:** Python 3.x
- **Libraries:**
  - `tkinter` - GUI development
  - `threading` - Thread-based parallelism
  - `multiprocessing` - Process-based parallelism
  - `random` - Random number generation
  - `time` - Time delays and simulation

## Running the Labs

Each lab can be run independently. Navigate to the specific lab directory and run:

```bash
python Lab_X.py
```

For labs with multiple parts:
```bash
python Lab_X_Part1.py
python Lab_X_Part2.py
```

## Key Learning Outcomes

- Implementation of concurrent and parallel algorithms
- Understanding of synchronization primitives (semaphores, locks, mutexes)
- Process and thread management in Python
- Problem-solving for classic OS synchronization problems
- Debugging concurrent programs

## Notes

- Each lab includes detailed documentation and comments
- Test cases are included where applicable
- Some labs have multiple solution approaches demonstrating different synchronization techniques