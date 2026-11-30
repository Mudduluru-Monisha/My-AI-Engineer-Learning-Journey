# Day 01 — Boundary Value Testing

## Program: Student Grade Calculator

**Objective:** Verify whether the grade calculator correctly handles valid marks, invalid marks and grading boundaries.

**Testing method:** Manual boundary value testing.

## Test Cases

| Input | Expected Grade | Expected Result | Actual Output | Test Status |
|---:|---|---|---|---|
| -1 | Invalid | Invalid marks | Invalid | Pass |
| 0 | F | Fail | Fail | Pass |
| 1 | F | Fail | Fail | Pass |
| 34 | F | Fail | Fail | Pass |
| 35 | E | Pass | Pass | Pass |
| 36 | E | Pass | Pass | Pass |
| 49 | E | Pass | Pass | Pass |
| 50 | D | Pass | Pass | Pass |
| 51 | D | Pass | Pass | Pass |
| 59 | D | Pass | Pass | Pass |
| 60 | C | Pass | Pass | Pass |
| 61 | C | Pass | Pass | Pass |
| 69 | C | Pass | Pass | Pass |
| 70 | B | Pass | Pass | Pass |
| 71 | B | Pass | Pass | Pass |
| 79 | B | Pass | Pass | Pass |
| 80 | A | Pass | Pass | Pass |
| 81 | A | Pass | Pass | Pass |
| 89 | A | Pass | Pass | Pass |
| 90 | A+ | Pass | Pass | Pass |
| 91 | A+ | Pass | Pass | Pass |
| 99 | A+ | Pass | Pass | Pass |
| 100 | A+ | Pass | Pass | Pass |
| 101 | Invalid | Invalid marks | Invalid | Pass |

## Testing Summary

- Total test cases: 24
- Test cases passed: 24
- Test cases failed:0
- Bugs identified: 0
- Testing method: Manual

## Code Review Observations

- Overlapping conditions at 35 marks do not affect the current output but should be improved.
- Redundant upper-bound condition can be removed.
- Student name and marks need to be included in the output.

## Program: Leap_year

**Objective:** Write a Python program that accepts a year from the user and determines whether it is a leap year according to the Gregorian calendar rules.

## Test Cases

| Input | Expected Result | Actual Result | Test status |
|---:|---|---|---|
|2024| Leap year | Leap year | Pass |
|2025| Not a leap year|	 Not a Leap year | Pass |
|2000| Leap year| Leap year | Pass |
|1900| Not a leap year|	Not a Leap year | Pass |
|2100| Not a leap year|	Not a Leap year | Pass |
|2400| Leap year| Leap year | Pass |
|2028| Leap year| Leap year | Pass |	
|0|	Invalid year| Invalid year | Pass |
|-100| Invalid year | Invalid year | Pass |

## Testing Summary

- Total test cases: 9
- Test cases passed: 9
- Test cases failed:0
- Bugs identified: 0
- Testing method: Manual

## Program: Basic Calculator

**Objective:** Create a calculator that accepts two numbers and an arithmetic operator from the user and performs the corresponding mathematical operation.

**Test Cases**

| Expression | Expected | Actual | Test status |
|---:|---|---|---|
|10 + 5	| 15 | 15 | Pass |
|10 - 15 | -5 | -5| Pass |
|5 * 4	| 20 |20 | Pass |
|10 / 4	| 2.5	| 2.5 | Pass |
|10 % 3	| 1	| 1 | Pass |
|10 // 3 | 3 | 3 | Pass |
|2 ** 3	| 8	| 8 | Pass |
|2.5 + 3.5	| 6 | 6	| Pass |
|-5 * 3	| -15	| -15 | Pass |
|10 / 0	| Error	| Error | Pass |
|10 % 0	| Error	| Error | Pass |
|10 // 0	|Error	| Error | Pass |
|0 ** -1	| Error	| Error | Pass |
|10 & 5	| Invalid operator | Invalid Oerator | Pass |

## Testing Summary

- Total test cases: 14
- Test cases passed: 14
- Test cases failed:0
- Bugs identified: 0
- Testing method: Manual

## Conclusion

Record whether all test cases passed and whether any improvements are required.