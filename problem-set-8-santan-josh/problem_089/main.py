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

found = False

# Check for an empty seat '*' with '#' on all four sides
r = 1
while r < m - 1:
    c = 1
    while c < n - 1:
        if rows[r][c] == '*':
            if rows[r][c-1] == '#' and rows[r][c+1] == '#' and rows[r-1][c] == '#' and rows[r+1][c] == '#':
                found = True
                r = m     # break out of both loops
                break
        c += 1
    r += 1

if found:
    print("YES")
else:
    print("NO")