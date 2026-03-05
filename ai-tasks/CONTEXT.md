# Context: Simple Calculator

## Tech Stack
- Language: Python 3.12
- Framework: None (basic calculator module)
- Testing: pytest

## Directory Structure
```
/tmp/bmad-test-repo/
├── main.py          # Calculator module with add/subtract functions
├── test_main.py     # Tests for calculator functions
├── README.md        # Project description
├── __pycache__/     # Python bytecode cache
└── ai-tasks/        # Empty directory for AI task tracking
```

## Key Files

### main.py
Core calculator module with current functions:
- `add(a: int, b: int) -> int`: Adds two numbers
- `subtract(a: int, b: int) -> int`: Subtracts b from a

### test_main.py
Tests for calculator functions:
- `test_add()`: Verifies add(2, 3) == 5
- `test_subtract()`: Verifies subtract(5, 3) == 2

### README.md
Brief project description indicating a basic calculator with add and subtract functions.

## Patterns

### Coding Conventions
- Type hints for function parameters and return values (int)
- Docstrings for all functions using triple quotes
- Simple, functional approach without classes

### Architectural Patterns
- Flat module structure (no packages)
- Direct function definitions at module level

### Testing Patterns
- One test function per operation
- Simple assert-based testing
- Import functions directly from main module

## Dependencies
- **External**: pytest (for testing, not currently installed in environment)
- **Internal**: None

## Relevant Code

### Current Implementation (main.py)
```python
"""Simple calculator module."""

def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

def subtract(a: int, b: int) -> int:
    """Subtract b from a."""
    return a - b
```

### Current Tests (test_main.py)
```python
"""Tests for calculator."""
from main import add, subtract

def test_add():
    assert add(2, 3) == 5

def test_subtract():
    assert subtract(5, 3) == 2
```

## Future Work
- Add `multiply(a: int, b: int) -> int` function
- Add `divide(a: int, b: int) -> float` function (handle division by zero)
- Update tests to include multiply and divide operations
