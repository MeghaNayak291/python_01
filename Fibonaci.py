import math
n=int(input("enter a number to check"))
d=5*n**2-4
d1=5*n**2+4
if(math.sqrt(d)%1==0 or (math.sqrt(d1)%1==0)):
   print(f"{n} is a fibonacci number")
else:
   print(f"{n} is not a fibonacci number")

