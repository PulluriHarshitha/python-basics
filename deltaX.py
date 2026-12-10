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

n = 121
temp = n
rev = 0
while n > 0:
    digit = n % 10
    rev =rev * 10+ digit
    n = n // 10
if temp == rev:
    print("Palindrome")
else:
    print("Not Palindrome")

n = 146
temp = n
rev = 0
while n > 0:
    digit = n % 10
    rev = rev *10+digit
    n = n//10
if temp == rev:
    print("palindrome")
else:
    print("not palindrome")


n = 6
count = 0
for i in range(1, n + 1):
    if n % i == 0:
        count += 1
if count == 2:
    print("Prime")
else:

    print("Not Prime")

p = 0
fact = 1
for i in range(1, p + 1):
    fact = fact * i
print(fact)

n = 5
a = 0
b = 1
for i in range(n):
    print(a, end=" ")
    c = a + b
    a = b
    b = c

def fib(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fib(n-1)+fib(n-2)
terms = 5
print(fib(i),end =" ")

n = 153
digits = str(n)
power = len(digits)
total = 0
for d in digits:
    total += int(d) ** power
if total == n:
    print("Armstrong Number")
else:
    print("Not Armstrong")

#sum of digits
n = 1234
total = 0
while n > 0:
    digit = n %10
    total += digit
    n //=10
print(total)
