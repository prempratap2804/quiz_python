print("crud console application ")
task =[]
while True:
    print("select 1 for add item:")
    print("select 2 for view item:")
    print("select 3 for update item:")
    print("select 4 for delete item:")
    print("select 0 for exit the application:")

    user=int(input("enter your choice:"))
    if(user==1):
          n=int(input("how many item you want to add:"))
          for i in range(n):
           item = input("add item of your choice:")
           task.append(item)
          print(task)
    elif(user==2):
         if(len(task)>0):
           print("total tems in your list:")
           for i in range(len(task)):
            print(f"{i}:{task[i]}")
         else:
            print("no items in your list")
           
    elif(user==3):
          i=int(input("enter a index number where you want to update:"))
          if (0<=i<len(task)):
           item=input("enter item to update:")
           task[i]=item
           print("your updated list are:")
           for i in range(len(task)):
            print(f"{i}:{task[i]}")
          else:
           print("invalid index")

    elif(user==4):
               i=int(input("enter index number you want to delete from your list:"))
               if(0<i<len(task)):
                   task.pop(i)
                   print("your updated list are:")
                   for i in range(len(task)):
                    print(f"{i}:{task[i]}")
               else:
                        print("invalid index")

    elif(user==0):
            print("thankyou!!.....exit from the application")
            break
          

      
      