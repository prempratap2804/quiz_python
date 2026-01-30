n=int(input("enter a number:"))
temp=n
rev=0
while n>0:# jese hi n 0 hogya toh code ruk jyga
    digit=n%10 #last digit 
    rev=rev * 10 + digit #value
    n//=10 #jo valuee ho gyi usko htara h 
print("reverse is:",rev)
if temp==rev:
    print("palindrome")
else:
    print("not palindrome")

# or terko pta h reverse hm ek or trike s kr skte h 
#rev=n[::-1] ese krk