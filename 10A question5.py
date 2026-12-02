class ToDoList:
    def __init__(self):
        self.logbook = {}

    def add_task(self, task):
        self.logbook[task] = False

    def complete_task(self, task):
        if task in self.logbook:
            self.logbook[task] = True
            return f"{task}: Completed"
        else:
            return "Task does not exist"

    def display_tasks(self):
        print("Tasks:")
        for task,state in self.logbook.items():
            if state==True:
                return f"-{task}: Completed"
            else:
                return f"-{task}: Not Completed"

my_todo_list = ToDoList()
my_todo_list.add_task("Buy groceries")
my_todo_list.add_task("Wash the car")
print(my_todo_list.display_tasks())
my_todo_list.complete_task("Buy groceries")
print(my_todo_list.display_tasks())