#Algoritma 3
import math
number = 600851475143
squareRoot = math.ceil(math.sqrt(number))
largestPrime = 0
for i in range(2,squareRoot+1):
  if number % i == 0:
    number = number / i
    for j in range(2,i):
      if i % j == 0:
        break
    largestPrime = i
print(largestPrime)