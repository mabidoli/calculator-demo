# Plan: Add Multiply and Divide Functions

## Ideal State Criteria (ISC)

### Functional
- ISC-1: multiply(4, 5) returns 20
- ISC-2: divide(10, 2) returns 5.0
- ISC-3: multiply(-3, 3) returns -9
- ISC-4: divide(7, 2) returns 3.5

### Anti-Criteria
- ISC-A1: divide(a, 0) must raise ZeroDivisionError or return None

### Test Compatibility (ISC-TC)
- ISC-TC1: Tests must import multiply and divide from main module
- ISC-TC2: Test assertions must use simple assert statements like existing tests

## Implementation Steps

1. [ ] Step 1: Add multiply function to main.py with type hints and docstring
2. [ ] Step 2: Add divide function to main.py with type hints, docstring, and zero-division handling
3. [ ] Step 3: Update test_main.py to import multiply and divide functions
4. [ ] Step 4: Add test_multiply() function to verify multiplication works correctly
5. [ ] Step 5: Add test_divide() function to verify division works correctly
6. [ ] Step 6: Add test_divide_by_zero() to verify division by zero raises error
7. [ ] Step 7: Update README.md to mention multiply and divide functions

## Files to Modify
- `main.py` - Add multiply(a: int, b: int) -> int and divide(a: int, b: int) -> float functions
- `test_main.py` - Import and test multiply and divide functions with edge cases
- `README.md` - Update description to include multiply and divide operations

## Files to Create
- None (all changes are modifications to existing files)
