line = input().strip()

m = 0
n = 0
r = 0

i = 0
num = ""
field = 0   # 0 = m, 1 = n, 2 = r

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

# Last number is r
r = int(num)

# Read the theater layout
rows = []
i = 0
while i < m:
    rows.append(input().strip())
    i += 1

# Search row r for first '*'
target_row = rows[r]

col = 0
found = -1

while col < n:
    if target_row[col] == '*':
        found = col
        break
    col += 1

print(found)