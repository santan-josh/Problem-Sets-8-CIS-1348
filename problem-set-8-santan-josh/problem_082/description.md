## Problem: Last Available Bar Stool

### Description
Write a program that reads a string representing a row of bar stools at a restaurant and prints the index of the first available stool from right to left. If there are no available stools, print -1.
Each bar stool is represented by a character: '*' represents an empty stool and '#' represents an occupied stool.

### Input Format
Single line containing a string with '*' and '#' characters

### Output Format
Print a single integer representing the index of the first available stool when searching from right to left, or -1 if no stools are available

### Examples

---
Input:
```
*#*#***#*
```
Output:
```
8
```

---
Input:
```
*#*#***##
```
Output:
```
6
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
*#######
```
Output:
```
0
```

---
Input:
```
*
```
Output:
```
0
```
