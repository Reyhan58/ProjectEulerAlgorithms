#Algoritma 2
firstnumber = 0
secondnumber = 1
newnumber = 0
sum = 0
while newnumber < 4000000:
  newnumber = firstnumber + secondnumber
  firstnumber = secondnumber
  secondnumber = newnumber
  if newnumber % 2 == 0:
    sum += newnumber
print(sum)