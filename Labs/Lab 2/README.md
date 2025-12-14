# Rational Numbers Calculator

## Description

A GUI-based calculator for performing arithmetic operations on rational numbers (fractions). The application uses object-oriented programming principles and Tkinter for the graphical interface.

## Objectives

- Implement a `Rational` class for fractional arithmetic
- Practice object-oriented programming in Python
- Create a GUI application using Tkinter
- Implement fraction reduction to lowest terms
- Handle edge cases (division by zero, invalid input)

## How to Run

```bash
python Lab_2.py
```

## Features

### Rational Class Operations

- **Addition** - Add two rational numbers
- **Subtraction** - Subtract one rational from another
- **Multiplication** - Multiply two rational numbers
- **Division** - Divide one rational by another

### Automatic Simplification

All results are automatically reduced to their lowest terms using the Greatest Common Divisor (GCD) algorithm.

### Special Cases Handling

- **Integer Results** - Displayed without denominator (e.g., `6` instead of `6/1`)
- **Division by Zero** - Returns "NaN" (Not a Number)
- **Invalid Input** - Returns "NaN"

## GUI Layout

```
┌─────────────────────────────┐
│   Rational Numbers          │
├─────────────────────────────┤
│ Rational 1: [___] / [___]  │
│ Rational 2: [___] / [___]  │
│ Result:     [__________]    │
│                             │
│ [Add] [Subtract] [Multiply] │
│ [Divide]                    │
└─────────────────────────────┘
```

## Usage Example

**Input:**
- Rational 1: `3/4`
- Rational 2: `2/5`

**Operations:**
- Add: `23/20`
- Subtract: `7/20`
- Multiply: `3/10`
- Divide: `15/8`

## Implementation Details

### Rational Class

```python
class Rational:
    - numerator (int): Stores the sign and numerator
    - denominator (int): Always positive
    
    Methods:
    - add(secondRational) → Rational
    - subtract(secondRational) → Rational
    - multiply(secondRational) → Rational
    - divide(secondRational) → Rational
    - toString() → str
```

### Key Algorithms

**GCD (Greatest Common Divisor):**
- Uses iterative algorithm to find common factors
- Ensures fractions are in lowest terms

**Sign Handling:**
- Numerator carries the sign
- Denominator is always positive
- Simplifies comparison and arithmetic

## Error Handling

| Input Error | Result |
|-------------|--------|
| Denominator = 0 | "NaN" |
| Non-integer input | "NaN" |
| Empty fields | "NaN" |
| Division by 0/n | "NaN" |

## Technical Notes

- Built with Python's Tkinter library
- Uses type hints for better code documentation
- Implements `__future__` annotations for forward compatibility
- All arithmetic operations return new `Rational` objects (immutable design)

## Class Structure

```
GUI
├── Creates window and widgets
├── Handles button events
└── Calls Rational class methods

Rational
├── Stores fraction in lowest form
├── Implements arithmetic operations
└── Provides string representation
```

## Dependencies

- Python 3.x
- tkinter (usually included with Python)