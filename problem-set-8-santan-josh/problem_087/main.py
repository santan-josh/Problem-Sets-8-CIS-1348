line = input().strip()

m = 0
n = 0
c = 0

i = 0
num = ""
field = 0   # 0 = m, 1 = n, 2 = c

while i < len(line):
    if line[i] == ' ':
        if field == 0:
            m = int(num)
        elif field == 1:
            n = int(num)
        num = ""
        field += 1
    else:
        num += line[i]
    i += 1

# Last number is c
c = int(num)

# Read theater layout
rows = []
i = 0
while i < m:
    rows.append(input().strip())
    i += 1

# Search column c from top to bottom
row = 0
found = -1

while row < m:
    if rows[row][c] == '*':
        found = row
        break
    row += 1

print(found)