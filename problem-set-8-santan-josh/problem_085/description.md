## Problem: First Available Seat in Row

### Description
Write a program that reads a movie theater layout and a row number, and prints the column index of the first available seat in that row (searching left to right). The theater is represented as a grid where '*' is an empty seat and '#' is an occupied seat. Print -1 if there are no available seats in the given row.

### Input Format
First line: three integers m, n, and r (number of rows and columns, and the row to search)
Next m lines: strings of length n containing '*' and '#' characters

### Output Format
Print a single integer representing the column index of the first available seat in row r, or -1 if none

### Examples

---
Input:
```
3 5 1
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
3 5 2
*#*#*
***##
#*#*#
```
Output:
```
1
```

---
Input:
```
4 6 0
######
**####
####**
***###
```
Output:
```
-1
```

---
Input:
```
4 6 3
######
**####
####**
##*###
```
Output:
```
2
```

---
Input:
```
2 8 0
####*###
########
```
Output:
```
4
```

---
Input:
```
3 7 0
###****
##*####
*******
```
Output:
```
3
```

---
Input:
```
5 5 4
*****
#####
#*###
###*#
#####
```
Output:
```
-1
```
