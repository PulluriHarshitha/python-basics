a = 500
b = 200
c = 300

if a > b and a > c:
    print(a, "is largest" )

s = "python_programming"
print(s.strip())

numbers = [10, 50, 20, 80, 30]

smallest = numbers[0]

for num in numbers:
    if num < smallest:
        smallest = num

print("Smallest:", smallest)

a = "apple"
freq = {}
for char in a:
    if char in freq:
        freq[char] += 1
    else:
        freq[char] = 1
print(freq)

