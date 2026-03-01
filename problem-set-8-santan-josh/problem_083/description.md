## Problem: First Consecutive Empty Bar Stools

### Description
Write a program that reads a string representing a row of bar stools at a restaurant and prints the starting index of the first occurrence of 2 consecutive empty stools. If there are no 2 consecutive empty stools, print -1.
Each bar stool is represented by a character: '*' represents an empty stool and '#' represents an occupied stool.

### Input Format
Single line containing a string with '*' and '#' characters

### Output Format
Print a single integer representing the index of the first stool in the first pair of consecutive empty stools, or -1 if no such pair exists

### Examples

---
Input:
```
*#*#***#*
```
Output:
```
4
```

---
Input:
```
**######
```
Output:
```
0
```

---
Input:
```
########
```
Output:
```
-1
```

---
Input:
```
#######**
```
Output:
```
7
```

---
Input:
```
#*#*#*#*
```
Output:
```
-1
```

---
Input:
```
***
```
Output:
```
0
```

---
Input:
```
#*##***#
```
Output:
```
4
```
