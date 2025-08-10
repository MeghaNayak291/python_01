choice=[1,2,3,4]
print("CLACULATOR")
ch=int(input("enter the choice(1/2/3/4)"))
match ch:
  case 1:
    a=int(input("enter the value of  a"))
    b=int(input("enter the value of b"))
    if b!=0:
        c=a/b
        print("the division c",(c))
    else:
        print("ERROR:DIVISION BY ZERO")
      
  case 2:
        a=int(input("enter the value of  a"))
        b=int(input("enter the value of b"))
        c=a*b
        print("the multiplication of c",(c))
  case 3:
        a=int(input("enter the value of  a"))
        b=int(input("enter the value of b"))
        c=a-b
        print("subtraction of c",(c))
  case 4:
        a=int(input("enter the value of  a"))
        b=int(input("enter the value of b"))
        c=a+b
        print("the addition value of c",(c))
        
            
        