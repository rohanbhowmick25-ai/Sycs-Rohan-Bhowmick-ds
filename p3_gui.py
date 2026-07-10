import tkinter as tk
from tkinter import messagebox


# Node Class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Singly Linked List Class
class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node

    def delete(self, key):
        temp = self.head

        if temp is not None and temp.data == key:
            self.head = temp.next
            return True

        prev = None

        while temp is not None and temp.data != key:
            prev = temp
            temp = temp.next

        if temp is None:
            return False

        prev.next = temp.next
        return True

    def traverse(self):
        elements = []
        temp = self.head

        while temp:
            elements.append(str(temp.data))
            temp = temp.next

        return " -> ".join(elements) + " -> None" if elements else "Linked List is Empty"


# Create Linked List
sll = SinglyLinkedList()


# Insert Function
def insert_node():
    try:
        value = int(entry.get())
        sll.insert(value)
        messagebox.showinfo("Success", "Node Inserted Successfully")
        entry.delete(0, tk.END)
        display_list()
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid integer.")


# Delete Function
def delete_node():
    try:
        value = int(entry.get())

        if sll.delete(value):
            messagebox.showinfo("Success", "Node Deleted Successfully")
        else:
            messagebox.showerror("Error", "Value Not Found")

        entry.delete(0, tk.END)
        display_list()

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid integer.")


# Display Function
def display_list():
    result.config(text=sll.traverse())


# GUI Window
root = tk.Tk()
root.title("Singly Linked List")
root.geometry("500x350")
root.config(bg="lightblue")

# Heading
title = tk.Label(root,
                 text="Singly Linked List",
                 font=("Arial", 18, "bold"),
                 bg="lightblue")
title.pack(pady=10)

# Input Label
label = tk.Label(root,
                 text="Enter Value:",
                 font=("Arial", 12),
                 bg="lightblue")
label.pack()

# Entry Box
entry = tk.Entry(root, font=("Arial", 14), width=20)
entry.pack(pady=5)

# Buttons
tk.Button(root,
          text="Insert",
          width=15,
          bg="green",
          fg="white",
          command=insert_node).pack(pady=5)

tk.Button(root,
          text="Delete",
          width=15,
          bg="red",
          fg="white",
          command=delete_node).pack(pady=5)

tk.Button(root,
          text="Traverse",
          width=15,
          bg="blue",
          fg="white",
          command=display_list).pack(pady=5)

tk.Button(root,
          text="Exit",
          width=15,
          bg="black",
          fg="white",
          command=root.destroy).pack(pady=5)

# Result Label
result = tk.Label(root,
                  text="Linked List is Empty",
                  font=("Arial", 12),
                  bg="white",
                  width=45,
                  height=3,
                  relief="sunken")
result.pack(pady=15)

root.mainloop()