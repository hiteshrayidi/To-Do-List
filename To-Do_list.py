from tkinter import *
root=Tk()
root.title("To-Do list application")
root.geometry("500x500")
tasks=[]
def add_task():
    task=entry.get()
    if task!="":
        tasks.append(task)
        listbox.insert(END,task)
        entry.delete(0,END)
def delete_task():
    selected=listbox.curselection()
    if selected:
        index=selected[0]
        listbox.delete(index)
        tasks.pop(index)
def remove_task():
    listbox.delete(0,END)
    tasks.clear()
entry=Entry(root,width=40)
entry.pack()
add=Button(root,text="Add task",command=add_task)
add.pack()
delete=Button(root,text="Delete task",command=delete_task)
delete.pack()
remove=Button(root,text="Remove task",command=remove_task)
remove.pack()
listbox=Listbox(root,width=50,height=50)
listbox.pack()
root.mainloop()