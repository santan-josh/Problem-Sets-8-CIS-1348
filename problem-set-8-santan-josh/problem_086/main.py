line = input().strip()

m = 0
n = 0

i = 0
num = ""
field = 0   # 0 = reading m, 1 = reading n

while i < len(line):
    if line[i] == ' ':
        if field == 0:
            m = int(num)
            num = ""
            field = 1
        else:
            num += ""   # ignore extra spaces
    else:
        num += line[i]
    i += 1

# Last number is n
n = int(num)

# Read theater layout
rows = []
i = 0
while i < m:
    rows.append(input().strip())
    i += 1

# Search row by row
row = 0
found_row = -1
found_col = -1

while row < m:
    col = 0
    while col < n:
        if rows[row][col] == '*':
            found_row = row
            found_col = col
            row = m    # force exit both loops
            break
        col += 1
    row += 1

# Output
print(found_row, found_col)