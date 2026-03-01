## Problem: Fizzy's Perfect Seat

### Description
Fizzy loves sitting between strangers because he is annoying. Write a program that reads a movie theater layout and determines if there is an empty seat with occupied seats on both the left and right sides. The theater is represented as a grid where '*' is an empty seat and '#' is an occupied seat. Print "YES" if Fizzy should buy a ticket (there exists such a seat), otherwise print "NO".

### Input Format
First line: two integers m and n (number of rows and columns)
Next m lines: strings of length n containing '*' and '#' characters

### Output Format
Print "YES" if there exists an empty seat with occupied seats on both the left and right sides, otherwise print "NO"

### Examples

---
Input:
```
3 5
#*###
**#**
###*#
```
Output:
```
YES
```

---
Input:
```
2 8
##**##**
*****###
```
Output:
```
NO
```

---
Input:
```
3 6
#***##
******
######
```
Output:
```
NO
```

---
Input:
```
4 7
###**##
#**####
*******
##*####
```
Output:
```
YES
```

---
Input:
```
2 7
#**#*##
#####**
```
Output:
```
YES
```

---
Input:
```
3 8
####****
#***####
**######
```
Output:
```
NO
```

---
Input:
```
4 9
#########
####*####
*********
##*######
```
Output:
```
YES
```
