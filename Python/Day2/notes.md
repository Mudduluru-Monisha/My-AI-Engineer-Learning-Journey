# Day 02 — Python Loops and Problem Solving

## Topics Covered

- For loops and while loops
- range(), break and continue
- Nested loops
- Loop initialization and termination
- Counters and accumulators
- Boolean flags
- Updating multiple variables
- Modulus and floor division
- Compound assignment operators
- Input validation and edge cases
- Dry running and problem decomposition

## Programs Implemented

| Program | Review Status |
|---|---|
| Factorial | Correction required |
| Sum of digits | Logic correct |
| Fibonacci series | Correction required |
| Prime number checker | Logic correct |
| Prime numbers between 1 and 50 | Logic correct |
| Count digits | Logic correct |
| Multiplication table | Logic correct |
| Reverse integer | Logic correct |
| Number palindrome | Logic correct |
| Armstrong number | Logic correct |
| Perfect number | Logic correct |

## Concepts I Initially Struggled With

- Developing the Fibonacci sequence using multiple variables.
- Checking prime numbers using Boolean flags.
- Applying nested loops to find multiple prime numbers.
- Developing the formula for reversing an integer.
- Handling negative numbers during digit processing.

Received guidance and hints to understand these problems.

## Important Programming Patterns Learned

| Pattern | Operation |
|---|---|
| Counter | count += 1 |
| Addition accumulator | total += value |
| Multiplication accumulator | fact *= value |
| Extract last digit | num % 10 |
| Remove last digit | num //= 10 |
| Build reversed number | rev = rev * 10 + digit |
| Preserve original input | original_num = num |
| Ignore negative sign | abs(num) |
| Restore negative sign | rev = -rev |

## Mistakes and Corrections

### 1. Infinite loop with negative numbers

Floor division rounds towards negative infinity. Applying repeated floor division to a negative number may prevent the loop from terminating.

Learned to use abs() and preserve the original sign before processing digits.

### 2. Incorrect conditional sequence

Using separate if statements instead of an if-elif-else chain caused incorrect execution in factorial and Fibonacci programs.

Negative factorial inputs can enter an infinite loop, and zero Fibonacci terms can display two contradictory messages.

### 3. Variable shadowing

Used sum as a variable name, which shadows Python's built-in sum() function.

Prefer descriptive variable names such as total.

### 4. Unnecessary operations

Extracted digits while counting them even though the extracted value was not required.

Learned to remove unused operations and variables.

### 5. Unnecessary loop iterations

Learned that prime checking can terminate immediately after finding a divisor using break.

Learned that proper divisors of a positive integer cannot exceed half of that integer, reducing iterations in the perfect number program.

### 6. Edge case handling

- Zero has one digit.
- Factorial of zero is one.
- Zero is a palindrome and an Armstrong number.
- Numbers less than or equal to one are not prime.
- Negative numbers require appropriate validation or sign handling.

## Problem-Solving Progress

Initially struggled with reversing an integer. After understanding the digit-processing pattern, applied similar logic to palindrome and Armstrong number problems.

Implemented the perfect number problem by combining loops, conditions, divisibility and accumulators.

Learned that multiple problems can share the same underlying programming pattern.

## Code Quality Improvements

- Use descriptive variable names.
- Follow PEP 8 formatting.
- Avoid shadowing built-in functions.
- Remove redundant variables and operations.
- Preserve original values when needed.
- Validate inputs before processing.
- Prefer readable code over unnecessarily short code.
- Stop loops when further iterations are unnecessary.

## Revision Required

- Reimplement Fibonacci without hints.
- Reimplement prime number checker without hints.
- Reimplement primes between 1 and 50 without hints.
- Reimplement reverse integer independently.
- Correct factorial and Fibonacci conditional logic.
- Retest zero, negative and boundary inputs.

## Testing Status

All 11 programs were uploaded to GitHub and reviewed through code inspection. Actual runtime test results must be confirmed separately.

## Next Topic

Day 03 — Strings and String Manipulation

- String indexing and slicing
- String immutability
- String methods
- Character traversal
- String reversal
- Palindrome strings
- Counting vowels and words