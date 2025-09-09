class Node():
    def __init__(self, element, next_n=None):
        self.__element = element
        self.__next_n = next_n
        
    def get_element(self):
        return self.__element
    
    def get_next_n(self):
        return self.__next_n
    
    def set_next_n(self, oNode):
        self.__next_n = oNode
        
class LinkedListQueue():
    def __init__(self):
        self.__header = None
        self.__tail = None
        self.__size = 0
        
    def is_empty(self):
        return self.__size == 0
    
    def enqueue(self, element):
        if self.is_empty():
            new_node = Node(element, None)
            self.__header = new_node
            self.__tail = new_node
            self.__size += 1
        else:
            new_node = Node(element, None)
            self.__tail.set_next_n(new_node)
            self.__tail = new_node
            self.__size += 1
            
    def dequeue(self):
        if self.is_empty():
            raise IndexError('Queue is empty')
        else:
            first_node = self.__header
            self.__header = self.__header.get_next_n()
            self.__size -= 1
            return first_node.get_element()
            
    def first(self):
        if self.is_empty():
            raise IndexError('Queue is empty')
        else:
            return self.__header.get_element()
        
    def __len__(self):
        return self.__size
            
oQueue = LinkedListQueue()
oQueue.enqueue(1)
oQueue.enqueue(2)
oQueue.enqueue(3)
oQueue.enqueue(4)
oQueue.dequeue()
oQueue.dequeue()
print(oQueue.first())
oQueue.enqueue('A')
oQueue.enqueue('B')
oQueue.enqueue('C')
print(oQueue.first())
oQueue.dequeue()
oQueue.dequeue()
oQueue.dequeue()
oQueue.dequeue()
oQueue.dequeue()
print(len(oQueue))

            