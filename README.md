# Student Marks Analysis System

A command-line Python program that collects marks for any number of students, validates each entry, and generates a class report with total, average, highest and lowest marks, along with pass/fail counts.


---

## Features

- Accepts the number of students dynamically
- Collects marks (0–100) for each student using a loop
- Re-prompts until a valid mark is entered (input validation with `while`)
- Calculates total and average marks
- Finds the highest and lowest marks manually using loops
- Counts passed and failed students (pass mark: 35)
- Prints a per-student result and a final class analysis

---

## Concepts Practiced

- Lists and `append()`
- `for` loops with `range()`
- `while` loop for input validation
- Accumulator pattern (running total, counters)
- Finding max/min without built-in functions
- Conditional statements
- f-strings and number formatting (`:.2f`)

---

## Pass / Fail Rule

| Marks | Result |
|-------|--------|
| 35 and above | PASS |
| Below 35 | FAIL |

---

## How to Run

1. Make sure Python 3 is installed:
   ```bash
   python --version
   ```
2. Clone this repository or download the file.
3. Run the program:
   ```bash
   python student_marks_analysis.py
   ```
   *(Replace the filename with whatever you saved the script as.)*

---

## Sample Output

**Input**

```
Enter number of students: 3

Enter marks for Student 1:
Enter marks (0-100): 78

Enter marks for Student 2:
Enter marks (0-100): 30

Enter marks for Student 3:
Enter marks (0-100): 92
```

**Output**

```
=============================================
             CLASS REPORT
=============================================
Student 1: 78.0 marks
Result: PASS
Student 2: 30.0 marks
Result: FAIL
Student 3: 92.0 marks
Result: PASS

---------------------------------------------
             CLASS ANALYSIS
---------------------------------------------
Total Students : 3
Total Marks    : 200.0
Average Marks  : 66.67
Highest Marks  : 92.0
Lowest Marks   : 30.0
Passed         : 2
Failed         : 1
=============================================
       ANALYSIS COMPLETED SUCCESSFULLY
=============================================
```

**Invalid input example**

```
Enter marks (0-100): 150
Invalid marks! Enter marks between 0 and 100.
Enter marks again:
```

---

## Possible Improvements

- Handle zero or negative student counts (currently causes a division-by-zero error when 0 is entered)
- Handle non-numeric input with `try` / `except`
- Store student names along with marks (dictionaries)
- Add grade assignment and pass percentage
- Save the class report to a file (CSV or text)

---

## Tech

- **Language:** Python 3
- **Type:** Command-line application

---

## Author

**Dhruv Mahajan**
- GitHub: [Dhruv0450](https://github.com/Dhruv0450)
- LinkedIn: [Dhruv Mahajan](https://www.linkedin.com/in/dhruv-mahajan-0a15213a0/)

---

 If you found this useful, consider giving the repo a star!
