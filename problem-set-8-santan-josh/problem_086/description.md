## Problem: First Available Seat in Theater

### Description
Write a program that reads a movie theater layout and prints the row and column indices of the first available seat (starting from row 0, column 0). The theater is represented as a grid where '*' is an empty seat and '#' is an occupied seat. Print -1 -1 if there are no available seats.

### Input Format
First line: two integers m and n (number of rows and columns)
Next m lines: strings of length n containing '*' and '#' characters

### Output Format
Print two integers representing the row and column indices of the first available seat, or -1 -1 if none

### Examples

---
Input:
```
3 5
###*#
*####
#####
```
Output:
```
0 3
```

---
Input:
```
3 5
#####
##*##
#####
```
Output:
```
1 2
```

---
Input:
```
4 6
######
######
####**
######
```
Output:
```
2 4
```

---
Input:
```
2 8
########
###*####
```
Output:
```
1 3
```

---
Input:
```
3 3
###
###
###
```
Output:
```
-1 -1
```

---
Input:
```
5 4
####
####
*###
####
####
```
Output:
```
2 0
```

---
Input:
```
4 7
#######
#######
######*
#######
```
Output:
```
2 6
```
