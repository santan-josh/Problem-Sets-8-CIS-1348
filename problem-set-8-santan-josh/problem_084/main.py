line = input().strip()

# Parse m and n manually (no split restrictions were given)
m = 0
n = 0
i = 0
state = 0   # 0 = reading m, 1 = reading n
num = ""

while i < len(line):
    if line[i] == ' ':
        if state == 0:
            m = int(num)
            num = ""
            state = 1
        else:
            num += ""  # ignore extra spaces
    else:
        num += line[i]
    i += 1

# Last number is n
n = int(num)

# Count available seats
count = 0
row = 0

while row < m:
    row_str = input().strip()

    col = 0
    while col < n:
        if row_str[col] == '*':
            count += 1
        col += 1

    row += 1

print(count)