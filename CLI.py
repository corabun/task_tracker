# first project 
# Command Line Interface (CLI): Task Tracker

import json

from pathlib import Path

FILE = Path(__file__).parent / 'CLI.json'

# load_tasks helper
def load_tasks():
    try:
        data = json.loads(FILE.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        data = {}
    return {}


# saving tasks helper
def save_task(tasks):
    FILE.write_text(json.dumps(tasks, indent= 2))

# list the tasks
def list_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
        return
    for task, tid in tasks.items():
        print(f' [{tid}] {tasks}')


# adding tasks
def add_task(tasks):
    while True:
        task = input('task: ').strip()
        if task == 'back':
            break
        if not task:
            print('Empty task ignored.')
            continue
        if task in tasks:
            print('Task already exists.')
            continue
        new_id = max(tasks.values(), default=-1) + 1
        tasks[task] = new_id
        save_task(tasks)
        print(f'Added (ID: {new_id})')

        
# updating the tasks
def update_task(tasks):
    try:
        target_ID = int(input('ID to update: '))
    except ValueError:
        print('Invalid ID.')
    old_key = next((k for k, v in tasks.items() if v == target_ID),
                   None)
    if old_key is None:
        print('ID not found.')
        return
    new_task = input('update your task: ')
    if not new_task:
        print('Empty task ignored.')
        return
    tasks[new_task] = tasks.pop(old_key)
    save_task(tasks)
    print('Updated.')
            
            
# delete tasks
def delete_task(tasks):
    try:
        target_ID = int(input('ID to delete: '))
    except ValueError:
        print('invalid ID.')
        return
    old_key = next((k for k, v in tasks.items() if v == target_ID),
                       None)
    if old_key is None:
        print('ID not found.')
        return
    tasks.pop(old_key)
    save_task(tasks)
    print("Deleted.")
        
        
        
# call functions (add,update,delete)
def main():
    tasks = load_tasks()
    actions = {
        'add': add_task,
        'update': update_task,
        'delete': delete_task,
        'list': list_tasks,
    }
    while True:
        choice = input('add/update/delete from tasks list: ').strip().lower()
        if choice == 'quit':
            break
        if choice in actions:
            actions[choice](tasks)
        else: 
            print('Unknown command.')
        

if __name__ == '__main__':
    main() 
