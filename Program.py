import csv

class Task():
    def __init__(self, title, info, priority):
        self.title = title
        self.info = info
        self.priority = priority 
    def return_values(self):
        return self.title, self.info, self.priority


class todolist():
    def add_task(self, title, info, priority):
        task_dict = {'title': title, 'info': info, 'priority': priority}
        out_file = open(r"F:\py_project\Program_ToDoList\task.csv", "a", newline="")
        fielednames = ["title", "info", "priority"]
        csv_writer = csv.DictWriter(out_file, fieldnames=fielednames)
        csv_writer.writerow(task_dict)
        out_file.close()
    def remove_task(self, title):
        li_task = []
        r_out_file = open(r"F:\py_project\Program_ToDoList\task.csv", "r", newline="")
        csv_reader = csv.DictReader(r_out_file)
        for row in csv_reader:
            if row['title'] != title:
                li_task.append(row)
        r_out_file.close() 
        w_out_file = open(r"F:\py_project\Program_ToDoList\task.csv", "w", newline="")
        fielednames = ["title", "info", "priority"]
        csv_writer = csv.DictWriter(w_out_file, fieldnames=fielednames)
        csv_writer.writeheader()
        csv_writer.writerows(li_task)
        w_out_file.close()
    def show_task(self):
        r_out_file = open(r"F:\py_project\Program_ToDoList\task.csv", "r", newline="")
        csv_reader = csv.DictReader(r_out_file)
        i = 0
        for row in csv_reader:
            i += 1
            print(f"{i})سربرگ: {row['title']}\nتوضیح: {row['info']}\nدرجه حساسیت: {row['priority']}")
        r_out_file.close()

while True:
    print("-----------ToDoList-----------")
    print("1)اضافه کردن وظیفه")
    print("2)پاک کردن وظیفه")
    print("3)دیدن وظایف")
    print("5)خروج")
    print("-----------ToDoList-----------")
    num = int(input("عدد وارد کنید: "))
    if num == 1:
        add_title = input("enter title:")
        add_info = input("enter info:")
        add_priority = input("enter priority:")
        t1 = Task(add_title, add_info, add_priority)
        title, info, priority = t1.return_values()
        td = todolist()
        td.add_task(title, info, priority)
    if num == 2:
        remove_title = input("سر برگ وظیفه مورد نظر را وارد کنید: ")
        td = todolist()
        td.remove_task(remove_title)
    if num == 3:
        td = todolist()
        td.show_task()
    if num == 5:
        print("موفق باشید!")
        break
