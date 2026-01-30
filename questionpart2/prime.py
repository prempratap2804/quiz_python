n=int(input("enter an number:"))
if n<=1:
    print("not a prime number")
else:
   for i in range(2, int(n/2)+1):
       if n%i==0:
           print("not a prime number.")
           break
       else:
           print("prime number")