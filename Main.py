import json, keyboard
from Utils import clear
from datetime import date
import Commands 
def display_task():
    with open("To-do Items.json","r") as file:
        items : list[dict] = json.load(file)
    due_date = None
    print(f"{"_" * 25}")
    for task in items:
        due_date = date.fromisoformat(task["Due Date"])
        print(f"{task["Item"]} {"☑" if task['Status'] == True else "☐"} | DUE {due_date}")
    print(f"{"_" * 25}")


clear()
display_task()
print(""" ___COMMANDS___
- C = NEW TASK""")
while True:
    Commands.input_listener()
    display_task()
