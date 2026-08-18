a = int(input("Enter any number:"))
b= int(input("Enter the second number:"))
c= input("Please select an operation add/sub/mul/div:")
if c=="add" and a>0 and b>0:
    print("addition",a+b)
elif c=="sub"   and a>0 and b>0:
    print("subtraction",a-b)
elif c=="mul"   and a>0 and b>0:
    print("multiplication",a*b)
elif c=="div"   and a>0 and b>0:
    print("division",a%b)
else:  
    print("invalid number")          
