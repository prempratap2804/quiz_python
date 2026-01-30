file_name="tasks.txt"
 
def load_taasks():
    tasks=[]
    try:
     with open (file_name, "r") as file:
        for line in file:
            tasks.append(line.strip())
    except FileNotFoundError:
        pass
    return tasks 

def save_tasks(tasks):
    with open(file_name, "w") as file:
        for task in tasks:
            file.write(task + "\n")

def create(tasks):
    n=int(input("how many task u want to do.....:"))
    for i in range(n):
        item = input(f"add {i} task of your choice:")
        tasks.append(item)
    print("Task added successfully")

def read(tasks):
    if not tasks:
        print("no tasks available")
        return
    print("\n..task list..:-")
    for i, task in enumerate(tasks, start=0):
        print(f"{i}. {task}")  

def update(tasks):
    read(tasks)
    try:
        index=int(input("enter task number to update:"))
        if 0<=index <len(tasks):
              new_task=input("enter updated task:")
              tasks[index]=new_task
              print("task updated successfully")
        else:
             print("invalid index number")   
    except ValueError:
        print("enter valid number")

def delete(tasks):
    read(tasks)
    try:
        index=int(input("enter task number you wan tto delete:"))
        if(0<=index<len(tasks)):
            tasks.pop(index)
            print("task deleted successfully")
        else:
            print("wrong index number")  
    except ValueError:
        print("enter valid number")

def start():
    tasks=(load_taasks())
    while True:
        print("\nCRUD Console Application")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("0. Exit")

        user= int(input("Enter your choice: "))
        if user==1:
               create(tasks)
        elif user==2:
                read(tasks)
        elif user==3:
                update(tasks)
        elif user==4:
                delete(tasks)
        elif user==0:
                save_tasks(tasks)
                print("Thank you!!.....exit from the application")
                break
        else:
                print("invalid choice please try again")
              
start()       

                