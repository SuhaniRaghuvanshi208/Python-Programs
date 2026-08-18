# This program prints all prime numbers between 0 and 50
for i in range(0,50):
    a=True
    for j in range (2,int(i**0.5)+1):
        if i%j==0:
            a=False
            break
    if a:
        print(i,end=" ")