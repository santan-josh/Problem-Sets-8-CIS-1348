## Problem: Spagett's Center Stage

### Description
Spagett loves being the center of attention so he is looking for a seat where seats on the left, right, front, and back are all taken. Write a program that reads a movie theater layout and determines if there is an empty seat with occupied seats on all four sides. The theater is represented as a grid where '*' is an empty seat and '#' is an occupied seat. Print "YES" if Spagett should buy a ticket (there exists such a seat), otherwise print "NO".

### Input Format
First line: two integers m and n (number of rows and columns)
Next m lines: strings of length n containing '*' and '#' characters

### Output Format
Print "YES" if there exists an empty seat with occupied seats on all four sides (left, right, front, back), otherwise print "NO"

### Examples

---
Input:
```
3 5
#####
#*###
#####
```
Output:
```
YES
```

---
Input:
```
4 6
######
##*###
######
######
```
Output:
```
YES
```

---
Input:
```
3 5
#*###
#####
#####
```
Output:
```
NO
```

---
Input:
```
4 7
###*###
##***##
###*###
#######
```
Output:
```
NO
```

---
Input:
```
2 6
##*###
######
```
Output:
```
NO
```

---
Input:
```
5 5
#####
#*#*#
#####
#*###
#####
```
Output:
```
YES
```

---
Input:
```
3 7
#######
#**#**#
#######
```
Output:
```
NO
```
