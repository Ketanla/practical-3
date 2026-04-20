# odd_numbers.py

odd_numbers = []

for i in range(1, 101):
    if i % 2 != 0:
        odd_numbers.append(i)

print("Odd Numbers:", odd_numbers)
print("Minimum:", min(odd_numbers))
print("Maximum:", max(odd_numbers))
print("Sum:", sum(odd_numbers))