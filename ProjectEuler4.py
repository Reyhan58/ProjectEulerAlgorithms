#Algoritma 4
maxPalindrome = 0
for i in range(100,1000):
  for j in range(100,1000):
    newValue = str(i*j)
    newValueReversed = newValue[-1:-7:-1]
    if (newValue == newValueReversed) & (int(newValue) > maxPalindrome):
      maxPalindrome = int(newValue)
print(maxPalindrome)