text = input().strip()

i = 0
found = -1

while i < len(text) - 1:
    if text[i] == '*' and text[i+1] == '*':
        found = i
        break
    i += 1

print(found)