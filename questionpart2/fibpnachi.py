n=int(input("enter a number:"))
a,b=0,1
print("fibonachi number is:")
for i in range (n):
    print(a,end=" ")
    a,b=b,a+b
    