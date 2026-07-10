import time
from colorama import init, Fore, Style

init(autoreset=True)


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    # Insert at beginning
    def insert_at_beginning(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node

    # Insert at end
    def insert_at_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node
            new_node.prev = temp

    # Insert at position
    def insert_at_position(self, data, position):
        if position == 0:
            self.insert_at_beginning(data)
            return

        new_node = Node(data)
        temp = self.head
        count = 0

        while temp is not None and count < position:
            temp = temp.next
            count += 1

        if temp is None:
            self.insert_at_end(data)
        else:
            new_node.next = temp
            new_node.prev = temp.prev
            temp.prev.next = new_node
            temp.prev = new_node

    # Delete at beginning
    def delete_node_at_beginning(self):
        if self.head is None:
            print(Fore.RED + "List is empty.")
            return

        if self.head.next is None:
            self.head = None
        else:
            self.head = self.head.next
            self.head.prev = None

    # Delete at end
    def delete_node_at_end(self):
        if self.head is None:
            print(Fore.RED + "List is empty.")
            return

        if self.head.next is None:
            self.head = None
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.prev.next = None

    # Delete at position
    def delete_node_at_position(self, position):
        if self.head is None:
            print(Fore.RED + "List is empty.")
            return

        temp = self.head
        count = 0

        while temp is not None and count < position:
            temp = temp.next
            count += 1

        if temp is None:
            print(Fore.RED + "Invalid Position")
            return

        if temp == self.head:
            self.delete_node_at_beginning()
            return

        if temp.next:
            temp.next.prev = temp.prev

        if temp.prev:
            temp.prev.next = temp.next

    # Display list
    def display_list(self):
        if self.head is None:
            print(Fore.RED + "Doubly Linked List is Empty.")
            return

        print(Fore.GREEN + "\nDoubly Linked List:")
        temp = self.head

        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.next
        print("None")

    # Search
    def search_node(self, key):
        temp = self.head

        while temp:
            if temp.data == key:
                return True
            temp = temp.next

        return False

    # Length
    def length_of_list(self):
        temp = self.head
        count = 0

        while temp:
            count += 1
            temp = temp.next

        return count


def display_menu():
    print("\n" + "=" * 35)
    print(Style.BRIGHT + "DOUBLY LINKED LIST")
    print("=" * 35)
    print("1. Insert at Beginning")
    print("2. Insert at End")
    print("3. Insert at Position")
    print("4. Delete at Beginning")
    print("5. Delete at End")
    print("6. Delete at Position")
    print("7. Display List")
    print("8. Search")
    print("9. Length")
    print("10. Exit")


def main():
    dll = DoublyLinkedList()

    while True:
        display_menu()

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 1:
                data = int(input("Enter value: "))
                dll.insert_at_beginning(data)
                print(Fore.GREEN + "Inserted Successfully.")

            elif choice == 2:
                data = int(input("Enter value: "))
                dll.insert_at_end(data)
                print(Fore.GREEN + "Inserted Successfully.")

            elif choice == 3:
                data = int(input("Enter value: "))
                pos = int(input("Enter Position: "))
                dll.insert_at_position(data, pos)
                print(Fore.GREEN + "Inserted Successfully.")

            elif choice == 4:
                dll.delete_node_at_beginning()
                print(Fore.RED + "Deleted Successfully.")

            elif choice == 5:
                dll.delete_node_at_end()
                print(Fore.RED + "Deleted Successfully.")

            elif choice == 6:
                pos = int(input("Enter Position: "))
                dll.delete_node_at_position(pos)
                print(Fore.RED + "Deleted Successfully.")

            elif choice == 7:
                dll.display_list()

            elif choice == 8:
                key = int(input("Enter value to search: "))
                if dll.search_node(key):
                    print(Fore.GREEN + "Node Found.")
                else:
                    print(Fore.RED + "Node Not Found.")

            elif choice == 9:
                print(Fore.CYAN + f"Length of List = {dll.length_of_list()}")

            elif choice == 10:
                print("Exiting Program...")
                break

            else:
                print(Fore.YELLOW + "Invalid Choice.")

        except ValueError:
            print(Fore.RED + "Please enter valid integer values.")

        time.sleep(1)


if __name__ == "__main__":
    main()