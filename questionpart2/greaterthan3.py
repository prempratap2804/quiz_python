a=int(input("enter first number:"))
b=int(input("enter second number:"))
c=int(input("enter third number:"))
if a<b and c<b:
    print(f"{b} is greater than {a} and {c}")
elif b<a and c<a :
    print(f"{a} is greater than {b} and {c}")
else:
    print(f"{c} is greater than {b} and {a}")