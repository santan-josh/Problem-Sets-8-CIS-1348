text = input().strip()

count = 0
i = 0
while i < len(text):
    if text[i] == '*':
        count += 1
    i += 1

print(count)