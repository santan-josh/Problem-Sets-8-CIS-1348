text = input().strip()

i = 0
found = -1

while i < len(text):
    if text[i] == '*':
        found = i
        break
    i += 1

print(found)