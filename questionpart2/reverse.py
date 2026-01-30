n=int(input("enter a number:"))
rev=0
while n>0:# jese hi n 0 hogya toh code ruk jyga
    digit=n%10 #last digit 
    rev=rev * 10 + digit #value
    n//=10 #jo valuee ho gyi udki htara h 
print("reverse is:",rev)
