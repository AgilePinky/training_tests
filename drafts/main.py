import re

with open("input.txt") as f:
    text = [(row.strip()) for row in f]


print(text)
pattern = r'\s(#\w+)'
for row in text:
    print(re.findall(pattern, row.strip()))