a = 500
b = 200
c = 300

if a > b and a > c:
    print(a, "is largest" )

s = " python_programming "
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

#DSA
#ls = tc = o(n)
arr = [10, 20, 30, 40, 50]
target = 30
for i in range(len(arr)):
    if arr[i] == target:
        print("Found at index", i)
        break

#bs = tc =o(log n)
arr = [10, 20, 30, 40, 50, 60]
target = 40
low = 0
high = len(arr) - 1
while low <= high:
    mid = (low + high) // 2
    if arr[mid] == target:
        print("Found at index", mid)
        break
    elif arr[mid] < target:
        low = mid + 1
    else:
        high = mid - 1

#bubble sort tc = o(n2) 
arr = [5, 3, 8, 1]
n = len(arr)
for i in range(n):
    for j in range(0, n-i-1):
        if arr[j] > arr[j+1]:
            arr[j], arr[j+1] = arr[j+1], arr[j]
print(arr)

#stack-last in first out
stack = []
stack.append(10)
stack.append(20)
stack.append(30)
print(stack)
stack.pop()
print(stack[:-1])

#queue- first in first out
from collections import deque
q = deque()
q.append(10)
q.append(20)
q.append(30)
print(q)
q.popleft()
print(q)

#Find the second largest element
nums = [10, 40, 30, 20, 40]
element = list(set(nums))
element.sort()
print(element[-2])

#Find even and odd numbers
arr = [1, 2, 3, 4, 5, 6]
for num in arr:
    if num % 2 == 0:
        print(num, "Even")
    else:
        print(num, "Odd")

#find missing numbers
arr = [1,2,4,5]
n = 5
excepted = n*(n-1)//2
actual = sum(arr)
print(excepted-actual)

#Check whether two strings are anagrams
s1 = "listen"
s2 = "silent"
if sorted(s1) == sorted(s2):
    print("Anagram")
else:
    print("Not Anagram")

numbers = [1, 2, 3, 5, 6]
n = 6
total = n * (n + 1) // 2
actual_sum = sum(numbers)
missing = total - actual_sum
print("missing")