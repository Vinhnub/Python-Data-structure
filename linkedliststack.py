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
             
class LinkedList():
    def __init__(self):
        self.__header = None
        self.__size = 0
        
    def push_back(self, element):
        new_header = Node(element, self.__header)
        self.__header = new_header
        self.__size += 1
        
    def __len__(self):
        return self.__size
    
    def pop(self):
        if self.__size == 0:
            raise IndexError('LinkedList is empty')
        else:
            header_node = self.__header
            self.__header = self.__header.get_next_n()
            self.__size -= 1
            return header_node.get_element()
            
    def get_header(self):
        if self.__size == 0:
            raise IndexError('LinkedList is empty')
        else:
            return self.__header.get_element()
        
class Stack():
    def __init__(self):
        self.__data = LinkedList()
        
    def push(self, element):
        self.__data.push_back(element)
        
    def pop(self):
        result = self.__data.pop()
        return result
    
    def top(self):
        result = self.__data.get_header()
        return result
    
    def __len__(self):
        return len(self.__data)
    
    def is_empty(self):
        return len(self) == 0
    
    
    