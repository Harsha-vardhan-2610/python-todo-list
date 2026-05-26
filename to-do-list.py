import json


print("\n***--- WELCOME TO MY TO DO LIST ---***\n")
List = []

def load_from_file():
    global List
    try:
        with open("to-do-list.json", "r") as file:
            List = json.load(file)
    except FileNotFoundError:
        List = []

def save_to_file():
    with open("to-do-list.json", "w") as file :
        json.dump(List, file, indent = 4)

load_from_file()

while (True): 
    choice = input("Enter 'open' for opening the list or 'exit' to close the list: ")
    if choice == 'exit':
        print("Bye bye bye ---")
        exit()
    elif choice == 'open':
        break
    else:
        print("Invalid Choice, try again")

while (True):
    print("")
    print("1. Add Task")
    print("2. Tasks List")
    print("3. Remove Task")
    print("4. Mark task as done")
    print("5. Exit")
    print("")

    try:
        n = int(input("Enter the number: "))
    except ValueError:
        print("Invalid input, it must be a number")
        continue
        
    if n == 1:
        s = input("Enter the Task: ")
        List.append({'Task' : s, 'done' : False})
        save_to_file()

    elif n == 2:
        if not List:
            print("No Tasks are there")
        else:
            for i, item in enumerate(List, start = 1):
                status = "✔️" if item['done'] else "❌"
                print(f"{i}. {item['Task']} - {status}")
    
    elif n == 3:
        if not List:
            print("No Tasks are there")
        else:
            for i, item in enumerate(List, start = 1):
                status = "✔️" if item['done'] else "❌"
                print(f"{i}. {item['Task']} - {status}")
            
            x = int(input("Enter the Task no: "))
            if x < 1 or x > len(List):
                print("Invalid Number")
            else:
                print(f"Task {List[x - 1]['Task']} is deleted...")
                del List[x - 1]
                save_to_file()
    
    elif n == 4:
        if not List:
            print("No tasks are there")
        else:
            for i, item in enumerate(List, start = 1):
                status = "✔️" if item['done'] else "❌"
                print(f"{i}. {item['Task']} - {status}")

            x = int(input("Enter the Task no: "))
            if x < 1 or x > len(List):
                print("Invalid Number")
            else:
                List[x - 1]['done'] = True
                print(f"Task '{List[x - 1]['Task']}' marked as done!")
                save_to_file()
    
    elif n == 5:
        break
    
    else:
        print("Invalid Choice, try again")