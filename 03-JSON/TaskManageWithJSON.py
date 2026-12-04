import json

class TaskManage():

    def __init__(self):
        self.task = []

    def SaveTask(self):
        with open("task.json", "w") as file:
            json.dump(self.task, file, indent=4)

    def LoadTask(self):
        try:
            with open("task.json", "r") as file:
                self.task = json.load("task.json")
        except(FileNotFoundError, json.JSONDecodeError):
            self.task = []

    def AddTask(self):
        print("--- Add a Task ---\n")
        while True:
            title = input("Enter task title : ").strip()
            if not title:
                print("Task title cannot be empty.")
                continue

            if any(task["title"].lower() == title.lower() for task in self.task):
                print(f"{title} is already in your task list.")
                continue

            self.task.append({"title" : title,  "status" : "Pending"})
            print("Task added successfully!\n")
            break


    def SeeTasks(self):
        print("\n--- Your Tasks ---\n")
        num = 1

        if len(self.task) == 0:
            print("No Task Added.\n Please add the task.\n")
            return 0          

        for task in self.task:
            print(f"{num}  {task['title']} : {task['status']}\n")
            num += 1



    def  DeleteIt(self): 
        print("\nDelete Task\n")
        length = len(self.task)
        if length == 0:
            print("Please add the task first!!")
            return 0
        self.SeeTasks()
        print()

        while True:
            try:
                choice = int(input("\nEnter the task number which you want to delete : \n"))
            except ValueError:
                print("Please enter a number.\n")
                continue


            if choice < 1 or choice > length:
                print(f"Choice should be in between 1-{length}.\n")
                continue
            
            del self.task[choice-1]
            print("Task has been deleted successfully!!")
            break


    def MarkDone(self):
        print("\n--- Your Tasks ---\n")

        length = len(self.task)
        if length == 0:
            print("Please add the task first!!")
            return 0
        
        self.SeeTasks()

        while True:
            try:
                choice = int(input("Choose the task number which is done : "))
            except ValueError:
                print("Please enter a number.")
                continue

            if choice < 1 or choice > length:
                print(f"Choice should be in between 1-{length}.")
                continue
            
            markChoice = self.task[choice-1]
            if markChoice['status'] == "Done":
                print(f"{markChoice['title']} is already marked as done!!\n")
                break
            else:
                markChoice['status'] = "Done"
                print("Successfully Marked Done!!")
                break


    def PendingTask(self):
        print("\n--- Pending Tasks ---\n")
        
        num = 1
        alldone = 0 
        if len(self.task) == 0:
            print("Task is empty.\n Please add the task.")
            return 0
        
        for task in self.task:
            if task['status'] == "Pending":
                print(f"{num}]  {task['title']} : {task['status']}\n")
                num+=1
            else:
                alldone += 1

        if alldone == len(self.task):
            print("All tasks Done.\n")
            return 0


    def EditIt(self):
        print("\n--- Edit it ---\n")

        length = len(self.task)
    
        if length == 0:
            print("Task is empty.\n Add the task first.")
            return 0
        
        self.SeeTasks()

        while True:
            try:
                choice = int(input("Enter the task number which you want to edit : "))
            except ValueError:
                print("Enter a number!!")
                continue

            if choice < 1 or choice > length:
                print(f"Choice should be in between 1-{length}")
                continue

            editchoice = self.task[choice-1] 

            while True:
                newtitle = input("Enter the new title : ").strip()
            
                if not newtitle:
                    print("Title cannot be empty.")
                    continue

                
                if any(task['title'].lower == newtitle.lower() and task is not editchoice for task in self.task):
                    print(f"{newtitle} is already in your task list.")
                    continue

                editchoice['title'] = newtitle
                break

            while True:
                newstatus = input("Enter the status (done/pending) : ").strip().capitalize()
                if  newstatus not in ("Done", "Pending"):
                    print("Please enter either 'Done' or 'Pending'.")
                    continue

                editchoice['status'] = newstatus
                break

            print("Task updated successfully!!\n")
            break
                   


def main():
    manage = TaskManage()

    manage.LoadTask()

    print("         Task Manager        \n")
  
    while True:
        print("MENU : \n")
        print("1]  Add a task")
        print("2]  See my tasks")
        print("3]  Mark one done")
        print("4]  Edit it")
        print("5]  Delete it")
        print("6]  Pending task")
        print("7]  Exit")

        while True:
            try:
                choice = int(input("Enter your choice : "))
            except ValueError:
                print("Please enter a number.")
                continue

            
            if choice <= 0 or choice > 7 :
                print("Choice should be in between 1-7.\n")
                continue 

            if choice == 1:
                 manage.AddTask()
                 manage.SaveTask()

            elif choice == 2:
                manage.SeeTasks()

            elif choice == 3:
                manage.MarkDone()
                manage.SaveTask()

            elif choice == 4:
                manage.EditIt()
                manage.SaveTask()

            elif choice == 5:
                manage.DeleteIt()
                manage.SaveTask()

            elif choice ==  6:
                manage.PendingTask()

            elif choice == 7:
                print("Goodbye!!\n")
                return

            break


if __name__ == "__main__":
    main()
  