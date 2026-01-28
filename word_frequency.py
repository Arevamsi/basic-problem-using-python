from collections import Counter

file = open("text.txt", "r")
content = file.read()
file.close()

frequency = Counter(content.split())

print(frequency)  