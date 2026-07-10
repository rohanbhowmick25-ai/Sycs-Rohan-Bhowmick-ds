import tkinter as tk
from tkinter import messagebox


# ---------------- Node ----------------
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


# ------------- Doubly Linked List -------------
class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert_beginning(self, data):
        new = Node(data)

        if self.head is None:
            self.head = new
        else:
            new.next = self.head
            self.head.prev = new
            self.head = new

    def insert_end(self, data):
        new = Node(data)

        if self.head is None:
            self.head = new
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new
        new.prev = temp

    def insert_position(self, data, pos):
        if pos == 0:
            self.insert_beginning(data)
            return

        temp = self.head
        count = 0

        while temp is not None and count < pos:
            temp = temp.next
            count += 1

        if temp is None:
            self.insert_end(data)
            return

        new = Node(data)
        new.next = temp
        new.prev = temp.prev

        temp.prev.next = new
        temp.prev = new

    def delete_beginning(self):
        if self.head is None:
            return False

        if self.head.next is None:
            self.head = None
        else:
            self.head = self.head.next
            self.head.prev = None
        return True

    def delete_end(self):
        if self.head is None:
            return False

        if self.head.next is None:
            self.head = None
            return True

        temp = self.head

        while temp.next:
            temp = temp.next

        temp.prev.next = None
        return True

    def delete_position(self, pos):
        if self.head is None:
            return False

        if pos == 0:
            return self.delete_beginning()

        temp = self.head
        count = 0

        while temp is not None and count < pos:
            temp = temp.next
            count += 1

        if temp is None:
            return False

        if temp.next:
            temp.next.prev = temp.prev

        if temp.prev:
            temp.prev.next = temp.next

        return True

    def search(self, value):
        temp = self.head

        while temp:
            if temp.data == value:
                return True
            temp = temp.next

        return False

    def length(self):
        count = 0
        temp = self.head

        while temp:
            count += 1
            temp = temp.next

        return count

    def display(self):
        temp = self.head
        data = []

        while temp:
            data.append(str(temp.data))
            temp = temp.next

        if len(data) == 0:
            return "List is Empty"

        return " <-> ".join(data) + " <-> None"


dll = DoublyLinkedList()


# ---------------- Functions ----------------
def refresh():
    output.config(text=dll.display())


def insert_beginning():
    try:
        value = int(entry_value.get())
        dll.insert_beginning(value)
        refresh()
        messagebox.showinfo("Success", "Inserted at Beginning")
    except:
        messagebox.showerror("Error", "Enter valid integer")


def insert_end():
    try:
        value = int(entry_value.get())
        dll.insert_end(value)
        refresh()
        messagebox.showinfo("Success", "Inserted at End")
    except:
        messagebox.showerror("Error", "Enter valid integer")


def insert_position():
    try:
        value = int(entry_value.get())
        pos = int(entry_position.get())
        dll.insert_position(value, pos)
        refresh()
        messagebox.showinfo("Success", "Inserted Successfully")
    except:
        messagebox.showerror("Error", "Enter valid data")


def delete_beginning():
    if dll.delete_beginning():
        refresh()
    else:
        messagebox.showerror("Error", "List is Empty")


def delete_end():
    if dll.delete_end():
        refresh()
    else:
        messagebox.showerror("Error", "List is Empty")


def delete_position():
    try:
        pos = int(entry_position.get())

        if dll.delete_position(pos):
            refresh()
        else:
            messagebox.showerror("Error", "Invalid Position")

    except:
        messagebox.showerror("Error", "Enter Position")


def search():
    try:
        value = int(entry_value.get())

        if dll.search(value):
            messagebox.showinfo("Search", "Node Found")
        else:
            messagebox.showerror("Search", "Node Not Found")

    except:
        messagebox.showerror("Error", "Enter valid integer")


def show_length():
    messagebox.showinfo("Length", f"Length = {dll.length()}")


# ---------------- GUI ----------------
root = tk.Tk()
root.title("Doubly Linked List")
root.geometry("700x600")
root.configure(bg="#d6f5ff")

title = tk.Label(root,
                 text="DOUBLY LINKED LIST",
                 font=("Arial", 20, "bold"),
                 bg="#d6f5ff")
title.pack(pady=10)

tk.Label(root,
         text="Enter Value",
         bg="#d6f5ff",
         font=("Arial",12)).pack()

entry_value = tk.Entry(root, font=("Arial",12))
entry_value.pack(pady=5)

tk.Label(root,
         text="Enter Position",
         bg="#d6f5ff",
         font=("Arial",12)).pack()

entry_position = tk.Entry(root, font=("Arial",12))
entry_position.pack(pady=5)

frame = tk.Frame(root, bg="#d6f5ff")
frame.pack(pady=10)

tk.Button(frame,text="Insert Beginning",width=18,bg="green",fg="white",command=insert_beginning).grid(row=0,column=0,padx=5,pady=5)

tk.Button(frame,text="Insert End",width=18,bg="green",fg="white",command=insert_end).grid(row=0,column=1,padx=5,pady=5)

tk.Button(frame,text="Insert Position",width=18,bg="green",fg="white",command=insert_position).grid(row=1,column=0,padx=5,pady=5)

tk.Button(frame,text="Delete Beginning",width=18,bg="red",fg="white",command=delete_beginning).grid(row=1,column=1,padx=5,pady=5)

tk.Button(frame,text="Delete End",width=18,bg="red",fg="white",command=delete_end).grid(row=2,column=0,padx=5,pady=5)

tk.Button(frame,text="Delete Position",width=18,bg="red",fg="white",command=delete_position).grid(row=2,column=1,padx=5,pady=5)

tk.Button(frame,text="Search",width=18,bg="blue",fg="white",command=search).grid(row=3,column=0,padx=5,pady=5)

tk.Button(frame,text="Length",width=18,bg="orange",command=show_length).grid(row=3,column=1,padx=5,pady=5)

tk.Button(root,text="Display List",width=20,bg="purple",fg="white",command=refresh).pack(pady=10)

output = tk.Label(root,
                  text="List is Empty",
                  bg="white",
                  width=60,
                  height=4,
                  relief="sunken",
                  font=("Arial",12))
output.pack(pady=10)

tk.Button(root,
          text="Exit",
          bg="black",
          fg="white",
          width=15,
          command=root.destroy).pack(pady=10)

root.mainloop()