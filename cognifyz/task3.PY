print("TEMPERATURE CONVERSION")
n=int(input("enter 1 for feranite to celcius and 2 for celcius to feranite:"))
if n==1:
    fera_nite=int(input("enter temperature in feranite:"))
    c=(f-32)*5/9
    print("temperature in celcius is:",c)
elif n==2:
    cel_cius=int(input("enter temperature in celcius:"))   
    f=(c*9/5)+32
    print("temperature in feranite is:",f)

if n!=1 and n!=2:
    print("invalid input")    