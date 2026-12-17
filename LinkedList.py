# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# LinkedList class: a singly linked list storing elements in chained nodes
# ---------------------------------------------------------------------------
class LinkedList:
    # -----------------------------------------------------------------------
    # Inner Node class: holds a single value and a reference to the next node
    # -----------------------------------------------------------------------
    class Node:
        def __init__(self, element):
            self.element = element
            self.next = None
            
    # -----------------------------------------------------------------------
    # Initialize an empty linked list with length 0 and no head node
    # -----------------------------------------------------------------------
    def __init__(self):
        self.length = 0
        self.head = None

    # -----------------------------------------------------------------------
    # Return True if the linked list has no elements, False otherwise
    # -----------------------------------------------------------------------
    def is_empty(self):
        return self.length == 0
    
    # -----------------------------------------------------------------------
    # Append a new element to the end of the linked list
    # -----------------------------------------------------------------------
    def add(self, element):
        node = self.Node(element)
        if self.is_empty():
            self.head = node
        else:
            current_node = self.head
            while current_node.next is not None:
                current_node = current_node.next
            current_node.next = node
        self.length += 1

    # -----------------------------------------------------------------------
    # Find and remove the first node matching the given element
    # -----------------------------------------------------------------------
    def remove(self, element):
        previous_node = None
        current_node = self.head
        while current_node is not None and current_node.element != element:
            previous_node = current_node
            current_node = current_node.next
        if current_node is None:
            return        
        elif previous_node is not None:
            previous_node.next = current_node.next
        else:
            self.head = current_node.next
        self.length -= 1

# ---------------------------------------------------------------------------
# Example usage: create a linked list, add items, and remove an item
# ---------------------------------------------------------------------------
my_list = LinkedList()
print(my_list.is_empty())

my_list.add(1)
my_list.add(2)
print(my_list.is_empty())
print(my_list.length)

my_list.remove(1)
print(my_list.length)