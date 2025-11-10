tasks = []
tasksu = []
tasksp = []
tasksd = []
print("To add a new task press A and to delete a task press D and to edit a task press E and to start a task press P and to finish a task press O and for listing all the tasks press L and for finished tasks press LD and for started tasks press LP and for unstarted tasks press LU and to stop the program press X (for editing, deleting, staring or finishing tasks you will need its index number that you will get when listing all the tasks) ")
while True:
    order = input("What do you want to do ").upper()
    if order == "A":
        task = input("What is the task ")
        tasks.append(task)
        tasksu.append(task)
    elif order == "D":
        for index, item in enumerate(tasks):
            print(f"{index}: {item}")
        remove = int(input("What do you want to remove "))
        del tasks[remove]
    elif order == "E":
        for index, item in enumerate(tasks):
            print(f"{index}: {item}")
        index = int(input("write the index of the task you want to edit "))
        edit = input("Please write the new task ")
        del tasks[index]
        tasks.append(edit)
    elif order == "P":
        for index, item in enumerate(tasks):
            print(f"{index}: {item}")
        ptask = int(input("what is the task that you will start write the index "))
        tasksp.append(tasks[ptask])
        del tasksu[ptask]
    elif order == "O":
        for index, item in enumerate(tasks):
            print(f"{index}: {item}")
        dtask = int(input("what is the task that you finished "))
        tasksd.append(tasks[dtask])
        if dtask in tasksp:
            del tasksp[dtask]
        else:
            print("you didnt start this task to finish it")
    elif order == "L":
        for index, item in enumerate(tasks):
            print(f"{index}: {item}")
    elif order == "LD":
        for index, item in enumerate(tasksd):
            print(f"{index}: {item}")
    elif order == "LP":
        for index, item in enumerate(tasksp):
            print(f"{index}: {item}")
    elif order == "LU":
        for index, item in enumerate(tasksu):
            print(f"{index}: {item}")
    elif order == "X":
        break
    else:
        print("Invalid input")
        
        











        
