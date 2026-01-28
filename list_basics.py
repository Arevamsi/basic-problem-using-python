l1 = [12,13,21,45,56,34,89,104]
total = 0
for i in l1:
    total += i

#min
min = l1[0]
for i in l1:
    if i < min:
        min = i

#
max = l1[0]
for i in l1:
    if i > max:
        max = i
#avg

avg = total / len(l1)

print("sum:",total)
print("max:",max)
print("min:",min)
print("avg:",avg)