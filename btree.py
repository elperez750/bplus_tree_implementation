class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class DoubleLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_node(self, val):
        newNode = Node(val)
        current = self.head
        # if the list is empty, there is no need to sort and we set it as the head and the tail
        if current is None:
            self.head = newNode
            self.tail = newNode
            return
        if current.next is None:
            if current.data <= val:
                newNode.next = None
                newNode.prev = current
                current.next = newNode
                self.tail = newNode
            else:
                newNode.next = current
                current.prev = newNode
                self.head = newNode
        else:

            while current.next is not None:
                if current.data <= val and current.next.data > val:
                    newNode.next = current.next
                    newNode.prev = current
                    current.next.prev = newNode
                    current.next = newNode
                   
                    return
                elif current.data > val and current.prev.data <= val:
                    newNode.next = current
                    newNode.prev = current.prev
                    current.prev.next = newNode
                    current.prev = newNode
                    return

                current = current.next
            # If we reach the end of the list, that means that the new node is either the greatest or the smallest value in the list
            if current.data <= val:
                newNode.next = None
                newNode.prev = self.tail
                self.tail.next = newNode
                self.tail = newNode
            else:
                newNode.next = current
                newNode.prev = current.prev
                current.prev.next = newNode
                current.prev = newNode
                return
               
     
    def delete_all_instances(self, value):
        current = self.head
        if current == None:
            return
        
        if current.data == value and current.next == None:
            self.head = None
            self.tail = None
        
        else:
            while current != None:
                if current.data == value:
                    if current == self.head:
                        current.next.prev = None
                        self.head = current.next
                    elif current == self.tail:
                        current.prev.next = None
                        self.tail = current.prev
                    else:
                        current.next.prev = current.prev
                        current.prev.next = current.next
                    
                current = current.next
        
                

    def display(self):
        current = self.head
        while current is not None:
            print(current.data, end=", ")
            current = current.next

        


if __name__ == "__main__":
    print("Double Linked List")
    lst = DoubleLinkedList()

    lst.add_node(10)
    lst.add_node(1)
    lst.add_node(3)
    lst.add_node(5)
    lst.add_node(7)
    lst.add_node(9)
    lst.add_node(11)
    lst.add_node(13)
    lst.add_node(15)
    lst.add_node(17)
    lst.add_node(19)
    lst.add_node(21)
    lst.add_node(23)
    print("Original List:")
    lst.display()
    print("\nList after deleting all instances of 3:")
    lst.delete_all_instances(3)
    print(lst.head.data)
    print(lst.tail.data)
    lst.display()