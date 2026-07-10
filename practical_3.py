# Program to implement Singly Linked List

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    # Insert at the end
    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node

    # Delete a node by value
    def delete(self, key):
        temp = self.head

        # If head node contains the key
        if temp is not None and temp.data == key:
            self.head = temp.next
            temp = None
            print("Node deleted.")
            return

        prev = None
        while temp is not None and temp.data != key:
            prev = temp
            temp = temp.next

        if temp is None:
            print("Value not found.")
            return

        prev.next = temp.next
        temp = None
        print("Node deleted.")

    # Display the linked list
    def traverse(self):
        if self.head is None:
            print("Linked List is empty.")
            return

        temp = self.head
        print("Linked List:")
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")


# Main Program
sll = SinglyLinkedList()

while True:
    print("\n----- Singly Linked List -----")
    print("1. Insert")
    print("2. Delete")
    print("3. Traverse")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        value = int(input("Enter value to insert: "))
        sll.insert(value)
        print("Node inserted.")

    elif choice == 2:
        value = int(input("Enter value to delete: "))
        sll.delete(value)

    elif choice == 3:
        sll.traverse()

    elif choice == 4:
        print("Program Ended.")
        break

    else:
        print("Invalid Choice!")