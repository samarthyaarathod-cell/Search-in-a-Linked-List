# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Linked List class
class LinkedList:
    def __init__(self):
        self.head = None

    # Insert node at end
    def append(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node

    # Function to search key in linked list
    def search(self, key):
        current = self.head

        while current:
            if current.data == key:
                return True
            current = current.next

        return False


# Driver Code
ll = LinkedList()

# Creating linked list: 1 -> 2 -> 3
ll.append(1)
ll.append(2)
ll.append(3)

key = 3

if ll.search(key):
    print("true")
else:
    print("false")