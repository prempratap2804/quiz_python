rows = int(input("Enter number of rows: "))#input from user to get number of row


for i in range(1, rows + 1):#loop for each row
    for j in range(rows - i):#print space before number
        print(" ", end="")
    for z in range(1, i + 1):#print number in each row
        print(z, end="")

    print()
