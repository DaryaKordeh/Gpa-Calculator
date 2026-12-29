# GPA Calculator
A simple beginner-level Python program that calculates a weighted GPA (out of 20) from course grades and credit units.

## Features
- Add as many courses as you like
- Weighted GPA calculation (grade × units)
- Input validation (grades 0–20, units 1–6)
- Clean table report in the terminal
- Short performance level message

## Requirements
- Python 3.6 or higher
- No external libraries needed

## How to Run

```bash
git clone https://github.com/<DaryaKordeh>/gpa-calculator.git
cd gpa-calculator
python gpa_calculator.py
```

## Example

```
Welcome to the GPA Calculator!

Course name (press Enter to finish): Data Structures
Units (1-6): 3
Grade (0-20): 18

Course name (press Enter to finish): Calculus
Units (1-6): 3
Grade (0-20): 16

Course name (press Enter to finish):

Course              Units   Grade
----------------------------------------
Data Structures     3       18.00
Calculus            3       16.00
Total units: 6
Your GPA: 17.00 / 20  (Excellent)
```

## How It Works
The GPA is the sum of (grade × units) for all courses, divided by the total number of units:

```
GPA = Σ (grade × units) / Σ units
```

## What I Practiced

- Functions and return values
- Loops and conditions
- Lists and dictionaries
- Input validation with `try / except`
- Formatted output with f-strings

## Future Ideas

- Save results to a file
- Calculate the GPA needed in the next semester to reach a target
- Add a simple graphical interface

## Author
**Darya Kordeh** — Computer Engineering student


