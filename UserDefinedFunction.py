def sum(a,b):
    return a+b
print(sum(3,4))
def multiply(a,b):
    return a*b
print("The product is:",multiply(3,4))

# for multiple parameters we use  *args and **kwargs
def numbers(*args):
    total=0
    for i in args:
        total+=i
    return total
print("The sum of the numbers is:",numbers(1,2,3,4,5))
