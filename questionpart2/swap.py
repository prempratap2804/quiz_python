#a=int(input("enter number"))
#b=int(input("enter socond number:"))
#print(a,b)
def swap():
    a=int(input("enter a number:"))
    b=int(input("enter socond number:"))
   #a=a+b
    #b=a-b
    #a=a-b"""
    a,b=b,a
    return f"a={a},b={b}"
print(swap())