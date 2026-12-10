import time,keyboard,json
from datetime import datetime
from Utils import clear


def new_task(item_list : list = [""]) -> list:
    """ Adds tasks to the json file"""
    task_temp : dict = {"Item": "", "Status" : False, "Due Date" : ""}
    confirm = False

    while confirm == False:
        name = input(" ENTER TASK NAME: ")
        task_temp["Item"] = name
        clear()
        while True : # Used AI first time around for this loop, revisited and made absolutely sure I understand. The rest of this project is coded by hand (yay!)
            due_date = input("ENTER DUE DATE IN FORMAT YYYY-MM-DD: ").strip()
            try:
                parsed_date = datetime.fromisoformat(due_date)
                
                if parsed_date.date() < datetime.now().date():
                    print("INVALID : DATE CANNOT BE IN THE PAST. TRY AGAIN.")
                    continue
                    
                task_temp["Due Date"] = parsed_date
                break
            except ValueError:
                print("Invalid format or date. Please use YYYY-MM-DD (e.g., 2026-11-29).")
        clear()

        print(f"{task_temp["Item"]} {"☑" if task_temp['Status'] == True else "☐"} | DUE {due_date}")
        print("Would you like to add this to your tasks? Y/N")
        while True:
            event = keyboard.read_event()
            if event.event_type == keyboard.KEY_UP and event.name in ["y","n"]:
                if event.name == "y":
                    task_temp["Due Date"] = datetime.now().strftime("%Y-%m-%d")
                    with open("To-do Items.json","r") as file:
                        items : list[dict] = json.load(file)
                    items.append(task_temp)
                    with open("To-do Items.json", "w") as file:
                        json.dump(items, file, indent=4)
                    confirm = True
                else:
                    confirm = False
                    break
                    



def input_listener():
    shortcuts : dict = { "c" : new_task} # list of shortcuts
    while True:
        event = keyboard.read_event()

        if event.event_type == keyboard.KEY_UP:
            if event.name in shortcuts:
                shortcuts[event.name]()
                break
        else:
            continue
