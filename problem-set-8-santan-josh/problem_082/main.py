text = input().strip()

i = len(text) - 1
found = -1

while i >= 0:
    if text[i] == '*':
        found = i
        break
    i -= 1

print(found)