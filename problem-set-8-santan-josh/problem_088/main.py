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
            num += ""   # ignore additional spaces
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

# Look for '*' with '#' on left and right
r = 0
while r < m:
    c = 1  # start at 1 because we need c-1
    while c < n - 1:  # end at n-2 because we need c+1
        if rows[r][c] == '*' and rows[r][c-1] == '#' and rows[r][c+1] == '#':
            found = True
            r = m    # force exit both loops
            break
        c += 1
    r += 1

if found:
    print("YES")
else:
    print("NO")