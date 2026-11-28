# LAB 4 – Python Programming

**Student Name:** Arsh Chugh

## Question 1: FPL19 – NumPy Array Analyzer

This program creates a NumPy array and displays maximum, minimum, mean, selected elements using slicing, and an array after adding 5.

### Sample 1
Input:
```text
5
10 20 30 40 50
```
Output:
```text
Maximum: 50
Minimum: 10
Mean: 30.00
Elements at indices 1, 3, 5: [20 40]
Array after adding 5: [15 25 35 45 55]
```

### Sample 2
Input:
```text
6
-5 0 10 -10 20 5
```
Output:
```text
Maximum: 20
Minimum: -10
Mean: 3.33
Elements at indices 1, 3, 5: [  0 -10   5]
Array after adding 5: [ 0  5 15 -5 25 10]
```

### Sample 3
Input:
```text
4
2 4 6 8
```
Output:
```text
Maximum: 8
Minimum: 2
Mean: 5.00
Elements at indices 1, 3, 5: [4 8]
Array after adding 5: [ 7  9 11 13]
```

## Question 2: FPL20 – Pandas Filtering and Sorting

This program filters eligible students based on marks and attendance and sorts them by marks in descending order and names alphabetically for tied marks.

### Sample 1
Input:
```text
4
Aman 85 90
Rahul 55 80
Priya 70 85
Karan 90 60
```
Output:
```text
 Name  Marks  Attendance
 Aman   85.0        90.0
Priya   70.0        85.0
Total Eligible Students: 2
```

### Sample 2
Input:
```text
3
Aman 45 80
Rahul 55 60
Priya 50 70
```
Output:
```text
No Eligible Students
Total Eligible Students: 0
```

### Sample 3
Input:
```text
4
Rahul 80 90
Aman 80 85
Priya 90 95
Karan 80 80
```
Output:
```text
 Name  Marks  Attendance
Priya   90.0        95.0
 Aman   80.0        85.0
Karan   80.0        80.0
Rahul   80.0        90.0
Total Eligible Students: 4
```

## Question 3: FPL21 – Missing-Value Cleaning and Group Summary

This program replaces missing values with the mean of their category and displays the final average of each category.

### Sample 1
Input:
```text
5
Fruit 10
Fruit NA
Fruit 20
Vegetable 30
Vegetable NA
```
Output:
```text
Missing values filled: 2
Category Averages:
Fruit 15.00
Vegetable 30.00
Cleaned data saved successfully.
```

### Sample 2
Input:
```text
4
Apple 10
Banana 20
Apple 30
Banana 40
```
Output:
```text
Missing values filled: 0
Category Averages:
Apple 20.00
Banana 30.00
Cleaned data saved successfully.
```

### Sample 3
Input:
```text
6
A 10
B NA
A NA
B 30
C 40
C NA
```
Output:
```text
Missing values filled: 3
Category Averages:
A 10.00
B 30.00
C 40.00
Cleaned data saved successfully.
```

## Files Included
- FPL19.py
- FPL20.py
- FPL21.py
- cleaned_data.csv
- README.md

## Required Libraries
- NumPy
- Pandas
