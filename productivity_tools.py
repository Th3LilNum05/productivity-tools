# --- Node class ---
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

# --- Stack class for Undo/Redo ---
class Stack:
    def __init__(self):
        self.top = None

    def push(self, value):
        new_node = Node(value)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.top is None:
            return None
        value = self.top.value
        self.top = self.top.next
        return value

    def peek(self):
        return self.top.value if self.top else None

    def print_stack(self):
        current = self.top
        if not current:
            print("Stack is empty.")
        else:
            print("Stack:")
            while current:
                print(f"- {current.value}")
                current = current.next

# --- Queue class for Help Desk ---
class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, value):
        new_node = Node(value)
        if self.rear is None:
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

    def dequeue(self):
        if self.front is None:
            return None
        value = self.front.value
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        return value

    def peek(self):
        return self.front.value if self.front else None

    def print_queue(self):
        current = self.front
        if not current:
            print("Queue is empty.")
        else:
            print("Waiting customers:")
            while current:
                print(f"- {current.value}")
                current = current.next

# --- Undo/Redo CLI ---
def undo_redo_system():
    undo_stack = Stack()
    redo_stack = Stack()

    while True:
        print("\n--- Undo/Redo Manager ---")
        print("1. Perform action")
        print("2. Undo")
        print("3. Redo")
        print("4. View Undo Stack")
        print("5. View Redo Stack")
        print("6. Return to Main Menu")

        choice = input("Select an option: ")

        if choice == "1":
            action = input("Describe the action (e.g., Insert 'a'): ")
            undo_stack.push(action)
            redo_stack = Stack()  # clear redo stack
            print(f"Action performed: {action}")

        elif choice == "2":
            action = undo_stack.pop()
            if action:
                redo_stack.push(action)
                print(f"Undid action: {action}")
            else:
                print("No actions to undo.")

        elif choice == "3":
            action = redo_stack.pop()
            if action:
                undo_stack.push(action)
                print(f"Redid action: {action}")
            else:
                print("No actions to redo.")

        elif choice == "4":
            print("Undo Stack:")
            undo_stack.print_stack()

        elif choice == "5":
            print("Redo Stack:")
            redo_stack.print_stack()

        elif choice == "6":
            break

        else:
            print("Invalid option. Try again.")

# --- Help Desk CLI ---
def help_desk_system():
    queue = Queue()

    while True:
        print("\n--- Help Desk Ticketing System ---")
        print("1. Add customer")
        print("2. Help next customer")
        print("3. View next customer")
        print("4. View all waiting customers")
        print("5. Return to Main Menu")

        choice = input("Select an option: ")

        if choice == "1":
            name = input("Enter customer name: ")
            queue.enqueue(name)
            print(f"{name} added to the queue.")

        elif choice == "2":
            customer = queue.dequeue()
            if customer:
                print(f"Helped: {customer}")
            else:
                print("No customers in queue.")

        elif choice == "3":
            next_customer = queue.peek()
            if next_customer:
                print(f"Next customer: {next_customer}")
            else:
                print("No customers in queue.")

        elif choice == "4":
            queue.print_queue()

        elif choice == "5":
            break

        else:
            print("Invalid option. Try again.")

# --- Main Menu ---
def main():
    while True:
        print("\n=== Productivity Tools System ===")
        print("1. Undo/Redo Text Editor")
        print("2. Help Desk Ticketing System")
        print("3. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            undo_redo_system()
        elif choice == "2":
            help_desk_system()
        elif choice == "3":
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()

"""
=== Design Memo ===

Q: Why is a stack the right choice for undo/redo?
Stacks follow Last-In-First-Out (LIFO) behavior, which matches the logic of undo/redo perfectly. The last action performed is the first one to be undone. By maintaining two stacks (undo and redo), we can efficiently reverse and re-apply user actions by simply pushing and popping from the correct stack.

Q: Why is a queue better suited for the help desk?
Queues follow First-In-First-Out (FIFO) behavior, which is ideal for ticketing systems. The first customer to request help should be the first served. Using a queue ensures fairness and order in processing tickets, mimicking how real-life service lines work.

Q: How do your implementations differ from Python’s built-in lists?
Python lists can mimic stacks and queues but are less efficient in some operations. For example, removing the first item in a list (like queue.dequeue) is O(n) because it must shift all remaining items. Our linked-list-based stack and queue ensure that push, pop, enqueue, and dequeue are all O(1), making them more suitable for performance-critical systems.

"""
