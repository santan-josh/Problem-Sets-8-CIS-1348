## Problem: First Available Seat in Column

### Description
Write a program that reads a movie theater layout and a column number, and prints the row index of the first available seat in that column (searching top to bottom). The theater is represented as a grid where '*' is an empty seat and '#' is an occupied seat. Print -1 if there are no available seats in the given column.

### Input Format
First line: three integers m, n, and c (number of rows and columns, and the column to search)
Next m lines: strings of length n containing '*' and '#' characters

### Output Format
Print a single integer representing the row index of the first available seat in column c, or -1 if none

### Examples

---
Input:
```
3 5 2
*#*#*
***##
#*#*#
```
Output:
```
0
```

---
Input:
```
3 5 1
*#*#*
*#*##
#*#*#
```
Output:
```
2
```

---
Input:
```
4 6 3
######
**#*##
####**
***###
```
Output:
```
1
```

---
Input:
```
2 8 5
####*###
########
```
Output:
```
-1
```

---
Input:
```
3 7 4
###****
##*####
*******
```
Output:
```
0
```

---
Input:
```
5 5 2
###*#
#####
##*##
###*#
#####
```
Output:
```
2
```

---
Input:
```
4 6 0
####**
####**
#**###
***###
```
Output:
```
3
```
