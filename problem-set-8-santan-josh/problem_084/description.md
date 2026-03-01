## Problem: Available Movie Theater Seats

### Description
Write a program that reads the dimensions and layout of a movie theater and counts the number of available seats.
The theater is represented as an m by n grid where each seat is represented by a character: '*' represents an empty seat and '#' represents an occupied seat.
Print the total number of available seats.

### Input Format
First line: two integers m and n representing the number of rows and columns
Next m lines: strings of length n containing '*' and '#' characters

### Output Format
Print a single integer representing the number of available seats

### Examples

---
Input:
```
3 5
*#*#*
***##
#*#*#
```
Output:
```
8
```

---
Input:
```
4 4
****
****
****
****
```
Output:
```
16
```

---
Input:
```
2 6
######
######
```
Output:
```
0
```

---
Input:
```
1 5
*#*#*
```
Output:
```
3
```

---
Input:
```
5 3
*#*
***
##*
*##
***
```
Output:
```
10
```

---
Input:
```
3 3
###
#*#
###
```
Output:
```
1
```
